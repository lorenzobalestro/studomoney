"""Chat com o Claude dentro do Estudio.

Cada mensagem roda o Claude Code em modo headless (`claude -p`) na pasta do projeto,
continuando a mesma conversa (--resume). O historico fica em chat.json.
"""
import json
import os
import shutil
import subprocess
import threading
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
BASE = AQUI.parent.parent
ARQ = AQUI / "chat.json"
CONTEXTO = AQUI / "chat_contexto.md"
SEM_JANELA = 0x08000000 if os.name == "nt" else 0

trava = threading.Lock()
estado = {"sessao": None, "msgs": [], "id": None, "antigas": []}
vivo = {"proc": None, "passos": [], "texto": "", "inicio": 0.0}


def carregar():
    if ARQ.exists():
        try:
            estado.update(json.loads(ARQ.read_text(encoding="utf-8")))
        except Exception:  # noqa: BLE001
            pass


def salvar():
    ARQ.write_text(json.dumps(estado, ensure_ascii=False, indent=1), encoding="utf-8")


def exe_claude():
    """Acha o claude.exe de verdade (evita passar texto pelo cmd.exe do claude.cmd)."""
    cmd = shutil.which("claude")
    if cmd:
        real = Path(cmd).parent / "node_modules" / "@anthropic-ai" / "claude-code" / "bin" / "claude.exe"
        if real.exists():
            return str(real)
    return shutil.which("claude.exe") or cmd


def ocupado():
    return vivo["proc"] is not None


# ---------- conta do Claude (cada PC entra com a propria conta) ----------
_conta = {"t": 0.0, "dados": None}


def conta(forcar=False):
    """Quem esta logado no Claude Code deste PC. Guarda por 20 s para nao rodar o claude toda hora."""
    if not forcar and _conta["dados"] and time.time() - _conta["t"] < 20:
        return _conta["dados"]
    exe = exe_claude()
    if not exe:
        d = {"instalado": False, "logado": False, "email": "", "plano": ""}
    else:
        try:
            r = subprocess.run([exe, "auth", "status", "--json"], capture_output=True, timeout=20,
                               creationflags=SEM_JANELA)
            j = json.loads(r.stdout.decode("utf-8", "replace") or "{}")
        except Exception:  # noqa: BLE001
            j = {}
        d = {"instalado": True, "logado": bool(j.get("loggedIn")), "email": j.get("email") or "",
             "plano": j.get("subscriptionType") or ""}
    _conta.update(t=time.time(), dados=d)
    return d


def entrar():
    """Abre o login do Claude (janela de terminal + navegador). A pessoa entra com a conta dela."""
    exe = exe_claude()
    if not exe:
        raise RuntimeError("Instale o Claude Code primeiro (rode instalar.ps1)")
    novo_console = 0x00000010 if os.name == "nt" else 0
    subprocess.Popen([exe, "auth", "login", "--claudeai"], cwd=str(BASE), creationflags=novo_console)
    _conta["t"] = 0.0
    return {"ok": True}


def sair():
    exe = exe_claude()
    if exe:
        subprocess.run([exe, "auth", "logout"], capture_output=True, timeout=30, creationflags=SEM_JANELA)
    _conta["t"] = 0.0
    return conta(True)


def ver():
    with trava:
        return {"msgs": estado["msgs"][-200:], "ocupado": ocupado(), "passos": vivo["passos"][-12:],
                "texto": vivo["texto"], "inicio": vivo["inicio"], "id": estado.get("id"),
                "antigas": [{"id": c["id"], "titulo": c["titulo"], "t": c["t"], "n": len(c["msgs"])} for c in estado.get("antigas", [])]}


def _titulo(msgs):
    for m in msgs:
        if m.get("quem") == "voce":
            t = " ".join(m["texto"].split())
            return t[:60] + ("…" if len(t) > 60 else "")
    return "Conversa"


def _guardar_atual():
    """Põe a conversa atual (se tiver mensagens) no histórico, no topo."""
    if not estado["msgs"]:
        return
    cid = estado.get("id") or str(int(time.time() * 1000))
    antigas = [c for c in estado.setdefault("antigas", []) if c["id"] != cid]
    antigas.insert(0, {"id": cid, "titulo": _titulo(estado["msgs"]), "t": estado["msgs"][-1].get("t", time.time()),
                       "sessao": estado.get("sessao"), "msgs": estado["msgs"]})
    estado["antigas"] = antigas[:50]


def abrir(cid):
    with trava:
        if ocupado():
            raise RuntimeError("Espere o Claude terminar ou pare a resposta")
        alvo = next((c for c in estado.get("antigas", []) if c["id"] == cid), None)
        if not alvo:
            raise ValueError("Conversa não encontrada")
        _guardar_atual()
        estado["antigas"] = [c for c in estado["antigas"] if c["id"] != cid]
        estado.update(id=cid, sessao=alvo.get("sessao"), msgs=alvo["msgs"])
        salvar()


def apagar(cid):
    with trava:
        estado["antigas"] = [c for c in estado.get("antigas", []) if c["id"] != cid]
        salvar()


def resumo_ferramenta(nome, ent):
    ent = ent or {}
    if nome == "Bash" or nome == "PowerShell":
        return ent.get("description") or "Rodando comando"
    if nome in ("Read", "Write", "Edit"):
        acao = {"Read": "Lendo", "Write": "Escrevendo", "Edit": "Editando"}[nome]
        return f"{acao} {Path(ent.get('file_path', '')).name}"
    if nome in ("Grep", "Glob"):
        return "Procurando arquivos"
    return nome


def enviar(msg):
    msg = (msg or "").strip()
    if not msg:
        raise ValueError("Mensagem vazia")
    exe = exe_claude()
    if not exe:
        raise RuntimeError("Não achei o Claude Code instalado (comando claude)")
    if not conta()["logado"] and not conta(True)["logado"]:
        raise RuntimeError("Entre com a sua conta do Claude primeiro (botão Entrar no topo do chat)")
    with trava:
        if ocupado():
            raise RuntimeError("O Claude ainda está respondendo")
        if not estado.get("id"):
            estado["id"] = str(int(time.time() * 1000))
        estado["msgs"].append({"quem": "voce", "texto": msg, "t": time.time()})
        salvar()
        args = [exe, "-p", "--output-format", "stream-json", "--verbose", "--permission-mode", "auto",
                "--model", "opus", "--effort", "medium"]
        if CONTEXTO.exists():
            args += ["--append-system-prompt-file", str(CONTEXTO)]
        if estado.get("sessao"):
            args += ["--resume", estado["sessao"]]
        proc = subprocess.Popen(args, cwd=str(BASE), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, creationflags=SEM_JANELA)
        vivo.update(proc=proc, passos=[], texto="", inicio=time.time())
    threading.Thread(target=_rodar, args=(proc, msg), daemon=True).start()
    return {"ok": True}


def _rodar(proc, msg):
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
                            vivo["passos"].append(resumo_ferramenta(b.get("name"), b.get("input")))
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
        if sessao:
            estado["sessao"] = sessao
        passos = vivo["passos"][:]
        if erro:
            estado["msgs"].append({"quem": "erro", "texto": erro, "t": time.time()})
        else:
            estado["msgs"].append({"quem": "claude", "texto": final or vivo["texto"], "t": time.time(), "passos": passos})
        vivo.update(proc=None, passos=[], texto="")
        salvar()


def parar():
    p = vivo["proc"]
    if p:
        try:
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], creationflags=SEM_JANELA, capture_output=True)
        except Exception:  # noqa: BLE001
            p.kill()


def nova():
    with trava:
        if ocupado():
            raise RuntimeError("Espere o Claude terminar ou pare a resposta")
        _guardar_atual()
        estado["sessao"] = None
        estado["msgs"] = []
        estado["id"] = None
        salvar()


carregar()
