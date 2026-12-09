"""UGC: vídeos da "atendente" (modelo feita no Muse, muse.ai) para os perfis.

Cada projeto tem um chat próprio com o Claude (claude -p, --resume) para montar roteiro e
prompt do Muse juntos. O Claude altera o projeto chamando POST /api/ugc/salvar.
Depois o usuário gera o vídeo no Muse, sobe o arquivo aqui, aprova e escolhe contas/horário.
"""
import base64
import json
import re
import subprocess
import threading
import time
from pathlib import Path

import chat as _chat

AQUI = Path(__file__).resolve().parent
BASE = AQUI.parent.parent
ARQ = AQUI / "ugc.json"
CONTEXTO = AQUI / "ugc_contexto.md"
PASTA = BASE / "UGC"
CAMPOS = ("titulo", "roteiro", "prompt_muse", "legenda", "contas", "data", "hora", "obs", "status")
STATUS = ("roteiro", "gerar", "revisar", "aprovado", "agendado")

trava = threading.Lock()
estado = {"modelo": "", "projetos": []}
vivo = {"proc": None, "id": None, "passos": [], "texto": "", "inicio": 0.0}


def carregar():
    if ARQ.exists():
        try:
            estado.update(json.loads(ARQ.read_text(encoding="utf-8")))
        except Exception:  # noqa: BLE001
            pass


def salvar_arq():
    ARQ.write_text(json.dumps(estado, ensure_ascii=False, indent=1), encoding="utf-8")


def _proj(pid):
    p = next((x for x in estado["projetos"] if x["id"] == pid), None)
    if not p:
        raise ValueError("Projeto não encontrado")
    return p


def ver():
    with trava:
        return {"modelo": estado.get("modelo", ""), "projetos": estado["projetos"],
                "ocupado": vivo["proc"] is not None, "ocupado_id": vivo["id"],
                "passos": vivo["passos"][-12:], "texto": vivo["texto"], "inicio": vivo["inicio"]}


def novo(titulo=""):
    with trava:
        pid = str(int(time.time() * 1000))
        estado["projetos"].insert(0, {"id": pid, "titulo": titulo.strip() or "Novo vídeo da atendente",
                                      "status": "roteiro", "roteiro": "", "prompt_muse": "", "legenda": "",
                                      "contas": [], "data": "", "hora": "", "obs": "", "video": "",
                                      "criado": time.time(), "msgs": [], "sessao": None})
        salvar_arq()
        return {"id": pid}


def salvar(p):
    """Atualiza campos de um projeto (usado pela tela e pelo Claude) ou a descrição da modelo."""
    with trava:
        if "modelo" in p and not p.get("id"):
            estado["modelo"] = str(p["modelo"])
            salvar_arq()
            return {"ok": True}
        pr = _proj(p.get("id"))
        for k in CAMPOS:
            if k in p:
                v = p[k]
                if k == "status" and v not in STATUS:
                    raise ValueError(f"Status inválido: {v}")
                if k == "contas":
                    v = [str(x) for x in (v or [])]
                pr[k] = v
        if "modelo" in p:
            estado["modelo"] = str(p["modelo"])
        salvar_arq()
        return {"ok": True}


def apagar(pid):
    with trava:
        if vivo["id"] == pid and vivo["proc"]:
            raise RuntimeError("Espere o Claude terminar")
        estado["projetos"] = [x for x in estado["projetos"] if x["id"] != pid]
        salvar_arq()


def subir_video(pid, nome, b64):
    """Recebe o vídeo gerado no Muse (base64) e guarda em UGC/<id>.<ext>."""
    ext = (Path(nome or "video.mp4").suffix or ".mp4").lower()
    if ext not in (".mp4", ".mov", ".webm", ".m4v"):
        raise ValueError("Mande um vídeo (.mp4, .mov, .webm)")
    PASTA.mkdir(exist_ok=True)
    dados = base64.b64decode(b64.split(",", 1)[-1])
    with trava:
        pr = _proj(pid)
        destino = PASTA / f"{pid}{ext}"
        destino.write_bytes(dados)
        pr["video"] = f"UGC/{destino.name}"
        if pr["status"] in ("roteiro", "gerar"):
            pr["status"] = "revisar"
        salvar_arq()
        return {"ok": True, "video": pr["video"]}


def aprovar(pid):
    with trava:
        pr = _proj(pid)
        if not pr.get("video"):
            raise ValueError("Suba o vídeo do Muse antes de aprovar")
        if not pr.get("contas"):
            raise ValueError("Escolha pelo menos uma conta")
        if not (pr.get("data") and pr.get("hora")):
            raise ValueError("Escolha dia e horário")
        pr["status"] = "aprovado"
        pr["aprovado_em"] = time.time()
        salvar_arq()
        return {"ok": True}


# ---------------- chat do projeto ----------------
def enviar(pid, msg):
    msg = (msg or "").strip()
    if not msg:
        raise ValueError("Mensagem vazia")
    exe = _chat.exe_claude()
    if not exe:
        raise RuntimeError("Não achei o Claude Code instalado (comando claude)")
    with trava:
        if vivo["proc"]:
            raise RuntimeError("O Claude ainda está respondendo")
        pr = _proj(pid)
        pr["msgs"].append({"quem": "voce", "texto": msg, "t": time.time()})
        salvar_arq()
        cabeca = (f"[Projeto UGC id={pid}. Estado atual: {json.dumps({k: pr.get(k) for k in CAMPOS + ('video',)}, ensure_ascii=False)}."
                  f" Modelo/atendente: {estado.get('modelo') or '(ainda não definida)'}]\n\n")
        args = [exe, "-p", "--output-format", "stream-json", "--verbose", "--permission-mode", "auto",
                "--model", "opus", "--effort", "medium"]
        if CONTEXTO.exists():
            args += ["--append-system-prompt-file", str(CONTEXTO)]
        if pr.get("sessao"):
            args += ["--resume", pr["sessao"]]
        proc = subprocess.Popen(args, cwd=str(BASE), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, creationflags=_chat.SEM_JANELA)
        vivo.update(proc=proc, id=pid, passos=[], texto="", inicio=time.time())
    threading.Thread(target=_rodar, args=(proc, pid, cabeca + msg), daemon=True).start()
    return {"ok": True}


def _rodar(proc, pid, msg):
    final, erro, sessao = None, None, None
    try:
        proc.stdin.write(msg.encode("utf-8"))
        proc.stdin.close()
        for linha in proc.stdout:
            try:
                ev = json.loads(linha.decode("utf-8", "replace"))
            except ValueError:
                continue
            sessao = ev.get("session_id") or sessao
            if ev.get("type") == "assistant":
                for b in ev.get("message", {}).get("content", []):
                    with trava:
                        if b.get("type") == "text" and b.get("text", "").strip():
                            vivo["texto"] = b["text"]
                        elif b.get("type") == "tool_use":
                            vivo["passos"].append(_chat.resumo_ferramenta(b.get("name"), b.get("input")))
            elif ev.get("type") == "result":
                final = ev.get("result")
                if ev.get("is_error"):
                    erro = final or "Erro no Claude"
        proc.wait()
        if final is None and not erro:
            err = proc.stderr.read().decode("utf-8", "replace").strip()
            erro = err[-600:] if err else ("Parado" if proc.returncode else "Sem resposta")
    except Exception as e:  # noqa: BLE001
        erro = str(e)
    with trava:
        # recarrega: o Claude pode ter mudado o projeto pela API enquanto respondia
        try:
            pr = _proj(pid)
        except ValueError:
            pr = None
        if pr is not None:
            if sessao:
                pr["sessao"] = sessao
            if erro:
                pr["msgs"].append({"quem": "erro", "texto": erro, "t": time.time()})
            else:
                pr["msgs"].append({"quem": "claude", "texto": final or vivo["texto"], "t": time.time(),
                                   "passos": vivo["passos"][:]})
            salvar_arq()
        vivo.update(proc=None, id=None, passos=[], texto="")


def parar():
    p = vivo["proc"]
    if p:
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], creationflags=_chat.SEM_JANELA,
                       capture_output=True)


def ocupado():
    return vivo["proc"] is not None


carregar()
