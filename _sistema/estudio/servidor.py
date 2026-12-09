"""Estudio de Recortes: servidor local (so 127.0.0.1) que alimenta a janela do app.
Guarda tudo em dados.json, monta os videos com ../montar.py numa fila e serve as midias."""
import base64
import hashlib
import json
import mimetypes
import os
import random
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.parse
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import chat  # noqa: E402
import celular  # noqa: E402
import ugc  # noqa: E402

AQUI = Path(__file__).resolve().parent
SIS = AQUI.parent
BASE = SIS.parent
WEB = AQUI / "web"
CACHE = Path(os.environ.get("LOCALAPPDATA", str(AQUI))) / "EstudioRecortes" / "cache"
DADOS = AQUI / "dados.json"
LEGENDAS = SIS / "legendas.json"
MONTAR = SIS / "montar.py"
MUSICAS = BASE / "Músicas"
PERFIS = BASE / "Perfis"
# Perfil 1 usa as pastas que ja existiam; perfis novos ganham Perfis/<nome>/...
PERFIL_1 = {"id": "p1", "nome": "Perfil 1", "capas": ["Fotos capas", "Fotos modelo"], "prontos": "6 - Videos prontos"}
PASTAS_CONVERSAS = [BASE / "1 - Recortes flavinha", BASE / "2 - Recortes mesmo formato (outros perfis)"]
BIBLIOTECA = [
    ("1 - Recortes flavinha", "Recortes da flavinha"),
    ("2 - Recortes mesmo formato (outros perfis)", "Mesmo formato (outros perfis)"),
    ("3 - Recortes formato parecido", "Formato parecido"),
    ("4 - Selfies espelho", "Selfies no espelho"),
    ("5 - Estilo cabelo", "Estilo cabelo"),
    ("Originais/flavinha e testando", "Originais: flavinha e testando"),
    ("Originais/outros perfis", "Originais: outros perfis"),
    ("_arquivo/amostras/cand", "Amostras a conferir"),
]
IMG = {".webp", ".jpg", ".jpeg", ".png"}
AUD = {".mp3", ".m4a", ".wav", ".opus", ".webm"}
SEM_JANELA = 0x08000000 if os.name == "nt" else 0
PY = Path(sys.executable).with_name("python.exe") if os.name == "nt" else Path(sys.executable)
if not PY.exists():
    PY = Path(sys.executable)

trava = threading.Lock()
ultimo_ping = [0.0]


# ---------------- dados ----------------
def carregar():
    if DADOS.exists():
        d = json.loads(DADOS.read_text(encoding="utf-8"))
    else:
        d = {}
    d.setdefault("config", {})
    d["config"] = {"dur": 3.0, "zoom": 0.035, "paralelo": 2, "estilos": ["funk", "sertanejo"], "fim": "Leia a legenda",
                   "fim_dur": 1.2, "post_texto": "", "post_hashtags": "", **d["config"]}
    for k in ("capas", "conversas", "musicas", "videos"):
        d.setdefault(k, {})
    d.setdefault("atividade", [])
    if not d.get("perfis"):
        d["perfis"] = [dict(PERFIL_1)]
    if d.get("perfil") not in {p["id"] for p in d["perfis"]}:
        d["perfil"] = d["perfis"][0]["id"]
    # videos marcados como postados por fora do app (ex.: pelo chat) enquanto o servidor estava ligado
    pend = DADOS.with_name("postados_pendentes.json")
    if pend.exists():
        for r in json.loads(pend.read_text(encoding="utf-8")):
            d["videos"].setdefault(r, {}).setdefault("postado", time.time())
        os.replace(pend, pend.with_suffix(".aplicado"))
    return d


dados = carregar()


# ---------------- perfis ----------------
def perfil():
    return next(p for p in dados["perfis"] if p["id"] == dados["perfil"])


def prontos_dir():
    return BASE / perfil()["prontos"]


def pastas_capas():
    return [BASE / c for c in perfil()["capas"]]


def nome_pasta(nome):
    return re.sub(r'[\\/:*?"<>|]', "", nome).strip().rstrip(".")


def sem_prefixo(r):
    """Nome curto do video (sem a pasta de prontos do perfil) para o historico."""
    for p in dados["perfis"]:
        if r.startswith(p["prontos"] + "/"):
            return r[len(p["prontos"]) + 1:]
    return r


def criar_perfil(nome):
    nome = nome_pasta(nome)
    if not nome:
        raise ValueError("Escreva o nome do perfil.")
    if any(p["nome"].lower() == nome.lower() for p in dados["perfis"]):
        raise ValueError("Já existe um perfil com esse nome.")
    base = PERFIS / nome
    for sub in ("Fotos capas", "Fotos modelo", "Videos prontos"):
        (base / sub).mkdir(parents=True, exist_ok=True)
    n = max([int(p["id"][1:]) for p in dados["perfis"] if p["id"][1:].isdigit()] + [0]) + 1
    p = {"id": f"p{n}", "nome": nome, "capas": [rel(base / "Fotos capas"), rel(base / "Fotos modelo")],
         "prontos": rel(base / "Videos prontos")}
    dados["perfis"].append(p)
    dados["perfil"] = p["id"]
    atividade("voce", f"Criou o perfil {nome}")
    return p


def salvar():
    with trava:
        tmp = DADOS.with_suffix(".tmp")
        tmp.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
        os.replace(tmp, DADOS)


def atividade(tipo, msg):
    dados["atividade"].insert(0, {"t": time.time(), "tipo": tipo, "msg": msg})
    del dados["atividade"][2000:]
    salvar()


def legendas():
    return json.loads(LEGENDAS.read_text(encoding="utf-8")) if LEGENDAS.exists() else {"_geral": []}


def rel(p):
    return Path(p).resolve().relative_to(BASE.resolve()).as_posix()


def caminho(r):
    p = (BASE / r).resolve()
    if BASE.resolve() not in p.parents and p != BASE.resolve():
        raise ValueError("fora da pasta")
    return p


def chave(r):
    """Codigo da conversa: '002' para as da flavinha, nome do arquivo para as outras."""
    p = Path(r)
    if p.parent.name.startswith("1 - ") and re.match(r"^\d{3}_", p.name):
        return p.name[:3]
    return p.stem


# duração dos vídeos (ffprobe é lento): cache salvo em disco para o app abrir rápido
ARQ_DUR = Path(__file__).resolve().parent / "duracoes_cache.json"
try:
    _dur = {tuple(json.loads(k)): v for k, v in json.loads(ARQ_DUR.read_text(encoding="utf-8")).items()}
except Exception:  # noqa: BLE001
    _dur = {}
_dur_sujo = [False]


def _salvar_dur():
    if not _dur_sujo[0]:
        return
    _dur_sujo[0] = False
    try:
        tmp = ARQ_DUR.with_suffix(".tmp")
        tmp.write_text(json.dumps({json.dumps(list(k)): v for k, v in _dur.items()}), encoding="utf-8")
        tmp.replace(ARQ_DUR)
    except Exception:  # noqa: BLE001
        _dur_sujo[0] = True


def duracao(p):
    p = Path(p)
    k = (str(p), p.stat().st_mtime)
    if k not in _dur:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                           capture_output=True, text=True, creationflags=SEM_JANELA)
        try:
            _dur[k] = round(float(r.stdout.strip()), 1)
        except ValueError:
            _dur[k] = 0
        _dur_sujo[0] = True
    return _dur[k]


# ---------------- listas ----------------
def lista_capas():
    out = []
    for pasta in pastas_capas():
        for f in sorted(pasta.glob("*")) if pasta.exists() else []:
            if f.suffix.lower() in IMG:
                r = rel(f)
                info = dados["capas"].get(r, {})
                out.append({"rel": r, "arquivo": f.name, "pasta": pasta.name,
                            "nome": info.get("nome") or f.stem.replace("_", " "), "ativa": info.get("ativa", True)})
    return out


def lista_conversas():
    banco = legendas()
    out = []
    for pasta in PASTAS_CONVERSAS:
        for f in sorted(pasta.glob("*.mp4")) if pasta.exists() else []:
            r = rel(f)
            info = dados["conversas"].get(r, {})
            k = chave(r)
            out.append({"rel": r, "chave": k, "pasta": pasta.name, "dur": duracao(f),
                        "ativa": info.get("ativa", False), "nota": info.get("nota", ""),
                        "legendas": len(banco.get(k, []))})
    return out


# ---------------- aprovação de conversas novas ----------------
PARA_APROVAR = BASE / "Para aprovar"
REJEITADOS = BASE / "_arquivo" / "rejeitados"
DESTINO_APROVADOS = BASE / "2 - Recortes mesmo formato (outros perfis)"


def lista_aprovar():
    """Vídeos baixados esperando aprovação: '<views>_<perfil>_<id>.mp4'."""
    out = []
    for f in PARA_APROVAR.glob("*.mp4") if PARA_APROVAR.exists() else []:
        partes = f.stem.split("_")
        views = partes[0] if len(partes) >= 3 else ""
        perfil = "_".join(partes[1:-1]) if len(partes) >= 3 else ""
        out.append({"rel": rel(f), "arquivo": f.name, "views": views, "perfil": perfil,
                    "id": partes[-1] if len(partes) >= 3 else f.stem, "dur": duracao(f),
                    "mb": round(f.stat().st_size / 1e6, 1), "t": f.stat().st_mtime,
                    "n": _views_num(views)})
    out.sort(key=lambda x: -x["n"])
    return out


def _views_num(v):
    m = re.match(r"^([\d.,]+)(mil|k|mi|m)?$", (v or "").lower())
    if not m:
        return 0
    n = float(m.group(1).replace(",", "."))
    return n * {"mil": 1e3, "k": 1e3, "mi": 1e6, "m": 1e6}.get(m.group(2) or "", 1)


def _arquivo_aprovar(nome):
    f = (PARA_APROVAR / Path(nome).name)
    if f.suffix.lower() != ".mp4" or not f.is_file():
        raise ValueError("Vídeo não encontrado em Para aprovar")
    return f


def aprovar(nomes):
    DESTINO_APROVADOS.mkdir(exist_ok=True)
    nums = [int(m.group(1)) for x in DESTINO_APROVADOS.glob("*.mp4") if (m := re.match(r"^(\d{3})_", x.name))]
    prox = max(nums, default=0) + 1
    feitos = []
    for nome in nomes:
        f = _arquivo_aprovar(nome)
        novo = DESTINO_APROVADOS / f"{prox:03d}_{f.name}"
        shutil.move(str(f), str(novo))
        feitos.append(rel(novo))
        prox += 1
    if feitos:
        atividade("voce", f"Aprovou {len(feitos)} conversa(s) nova(s) para os recortes")
    return {"n": len(feitos), "rels": feitos}


def rejeitar(nomes):
    REJEITADOS.mkdir(parents=True, exist_ok=True)
    n = 0
    for nome in nomes:
        f = _arquivo_aprovar(nome)
        destino = REJEITADOS / f.name
        if destino.exists():
            destino = REJEITADOS / f"{f.stem}_{int(time.time())}{f.suffix}"
        shutil.move(str(f), str(destino))
        n += 1
    if n:
        atividade("voce", f"Rejeitou {n} conversa(s) baixada(s)")
    return {"n": n}


# ---------------- contas: cada uma abre num Chrome só dela ----------------
CHROME_EXE = next((c for c in [Path(os.environ.get("ProgramFiles", "")) / "Google/Chrome/Application/chrome.exe",
                                Path(os.environ.get("ProgramFiles(x86)", "")) / "Google/Chrome/Application/chrome.exe",
                                Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe"] if c.exists()), None)
CONTAS_DIR = Path(os.environ.get("LOCALAPPDATA", str(AQUI))) / "FIDEStu" / "contas"


def _dir_conta(conta):
    nome = re.sub(r"[^A-Za-z0-9._-]", "", conta or "")
    if not nome:
        raise ValueError("Conta inválida")
    return CONTAS_DIR / nome


def _logado_ig(d):
    """Tem cookie de sessão do Instagram (sessionid) ainda válido nessa pasta do Chrome?"""
    import sqlite3
    import tempfile
    for f in (d / "Default" / "Network" / "Cookies", d / "Default" / "Cookies"):
        if not f.exists():
            continue
        try:
            tmp = Path(tempfile.gettempdir()) / f"fide_ck_{d.name}.db"
            shutil.copyfile(f, tmp)  # o Chrome aberto trava o arquivo: lê uma cópia
            con = sqlite3.connect(str(tmp))
            # expires_utc: microssegundos desde 1601
            agora = int((time.time() + 11644473600) * 1e6)
            n = con.execute("SELECT COUNT(*) FROM cookies WHERE host_key LIKE '%instagram.com' AND name='sessionid' "
                            "AND (expires_utc=0 OR expires_utc>?)", (agora,)).fetchone()[0]
            con.close()
            tmp.unlink(missing_ok=True)
            return n > 0
        except Exception:  # noqa: BLE001
            continue
    return False


def lista_contas():
    ags = lista_agendados(False)
    out = []
    for pf in dados["perfis"]:
        c = pf["nome"]
        d = _dir_conta(c)
        meus = [a for a in ags if a.get("conta") == c]
        out.append({"conta": c, "perfil": pf["id"], "ativo": pf["id"] == dados.get("perfil"),
                    "videos": len(lista_videos(False, pf)), "postados": len(lista_videos(True, pf)),
                    "agendados": sum(1 for a in meus if a.get("status") == "agendado"),
                    "erros": sum(1 for a in meus if a.get("status") == "erro"),
                    "logado": _logado_ig(d),
                    "usado": (d / "Default").stat().st_mtime if (d / "Default").exists() else 0,
                    "chrome": bool(CHROME_EXE)})
    return out


def _bot_usando(d):
    """Chrome desse perfil aberto por automação (Playwright)? Aí uma janela nova abriria escondida dentro dele."""
    try:
        import psutil
    except ImportError:
        return False
    alvo = str(d).lower()
    for pr in psutil.process_iter(["name", "cmdline"]):
        try:
            if (pr.info["name"] or "").lower() != "chrome.exe":
                continue
            l = " ".join(pr.info["cmdline"] or []).lower()
            if alvo in l and "--remote-debugging" in l and "--type=" not in l:
                return True
        except (psutil.Error, TypeError):
            continue
    return False


def _janela_na_tela(d):
    """Se o perfil guardou a janela fora da tela (bot roda escondido em -2400), traz de volta.
    Só mexe com o Chrome desse perfil fechado (aberto, ele regrava o arquivo)."""
    f = d / "Default" / "Preferences"
    if not f.exists() or (d / "lockfile").exists():
        return
    try:
        pr = json.loads(f.read_text(encoding="utf-8"))
        wp = pr.get("browser", {}).get("window_placement") or {}
        if wp.get("left", 0) < 0 or wp.get("top", 0) < 0:
            wp.update({"left": 60, "top": 30, "right": 1360, "bottom": 980, "maximized": False})
            pr["browser"]["window_placement"] = wp
            f.write_text(json.dumps(pr, ensure_ascii=False), encoding="utf-8")
    except (OSError, ValueError, KeyError):
        pass


def abrir_conta(conta, onde="perfil", texto=""):
    if not CHROME_EXE:
        raise RuntimeError("Não achei o Google Chrome instalado")
    if conta not in [p["nome"] for p in dados["perfis"]]:
        raise ValueError("Conta não encontrada")
    d = _dir_conta(conta)
    d.mkdir(parents=True, exist_ok=True)
    url = {"perfil": f"https://www.instagram.com/{conta}/", "dm": "https://www.instagram.com/direct/inbox/",
           "business": "https://business.facebook.com/latest/content_calendar",
           "muse": "https://muse.ai/"}.get(onde, f"https://www.instagram.com/{conta}/")
    if _bot_usando(d):
        raise RuntimeError(f"O robô está usando @{conta} agora (lendo comentários/DM ou agendando). "
                           "Espera 1 ou 2 minutos e clica de novo.")
    _janela_na_tela(d)
    # posição explícita: o bot abre esse mesmo perfil escondido fora da tela e o Chrome guardaria essa posição
    # porta fixa por conta: se o Chrome dessa conta já estiver aberto (aberto pelo app), dá pra conectar nele igual
    porta = 9300 + [p["nome"] for p in dados["perfis"]].index(conta)
    extra = [f"--remote-debugging-port={porta}"]
    if onde == "muse" and texto:
        threading.Thread(target=_muse_escrever, args=(porta, texto), daemon=True).start()
    subprocess.Popen([str(CHROME_EXE), f"--user-data-dir={d}", "--no-first-run", "--no-default-browser-check",
                      "--window-position=60,30", "--window-size=1300,950", *extra,
                      "--new-window", url], creationflags=SEM_JANELA)
    atividade("voce", f"Abriu @{conta} no Chrome")
    return {"ok": True}


def _muse_escrever(porta, texto):
    """Escreve o prompt na caixa de mensagem do Muse (não envia). Se o Chrome da conta já estava aberto,
    a porta não pega: aí fica só o prompt copiado pra colar."""
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            for _ in range(30):
                try:
                    br = p.chromium.connect_over_cdp(f"http://127.0.0.1:{porta}")
                    break
                except Exception:  # noqa: BLE001
                    time.sleep(1)
            else:
                return
            for _ in range(60):
                pgs = [g for c in br.contexts for g in c.pages if "muse.ai" in g.url]
                if pgs:
                    break
                time.sleep(1)
            else:
                return
            caixa = pgs[-1].get_by_role("textbox", name="Mensagem").first
            caixa.wait_for(timeout=60000)
            caixa.click()
            pgs[-1].keyboard.insert_text(texto)
    except Exception:  # noqa: BLE001
        pass


def lista_musicas():
    out = []
    for f in sorted(MUSICAS.glob("*")) if MUSICAS.exists() else []:
        if f.suffix.lower() in AUD:
            r = rel(f)
            info = dados["musicas"].get(r, {})
            out.append({"rel": r, "nome": f.stem, "estilo": info.get("estilo", "outro"),
                        "ativa": info.get("ativa", True), "dur": duracao(f)})
    return out


def lista_videos(postados=False, pf=None):
    """Videos do perfil atual (ou de pf). Os ja postados ficam fora dos prontos (vao para a aba Postados)."""
    out = []
    PRONTOS = BASE / (pf or perfil())["prontos"]
    if not PRONTOS.exists():
        return out
    for f in sorted(PRONTOS.rglob("*.mp4")):
        if f.name.endswith(".tmp.mp4"):
            continue
        r = rel(f)
        meta = dados["videos"].get(r, {})
        if bool(meta.get("postado")) != postados:
            continue
        out.append({"rel": r, "postado": meta.get("postado", 0), "nome": f.stem, "pasta": f.parent.relative_to(PRONTOS).as_posix() if f.parent != PRONTOS else "",
                    "criado": meta.get("criado") or f.stat().st_mtime, "dur": duracao(f), "mb": round(f.stat().st_size / 1e6, 1),
                    "refeito": meta.get("refeito", 0), "separado": meta.get("separado", 0),
                    **{k: meta.get(k, "") for k in ("capa", "conversa", "legenda", "musica", "marca", "nota")}})
    out.sort(key=lambda v: v["criado"], reverse=True)
    if pf:
        for v in out:
            v["conta"] = pf["nome"]
    ordem = {r: i + 1 for i, r in enumerate(dados.get("ordem", {}).get((pf or perfil())["id"], []))}
    for v in out:
        v["ordem"] = ordem.get(v["rel"], 0)
    return out


def views_conversa(r):
    """Views do video original, tirado do nome do arquivo: 002_7mil_... = 7000, 026_505_... = 505."""
    m = re.match(r"^\d{3}_(\d+)(mil)?_", Path(r or "").name)
    return int(m.group(1)) * (1000 if m.group(2) else 1) if m else 0


def ordem_postagem():
    """Ordem para postar os videos do perfil atual, pensada para o algoritmo:
    - abre com os mais fortes (conversa com mais views no original, aprovados primeiro);
    - nunca a mesma capa duas vezes seguidas;
    - a mesma conversa so volta depois de varios posts (quem ve o perfil nao sente repeticao);
    - a mesma musica nao repete perto, e alterna funk/sertanejo;
    - reprovados ficam de fora; os fortes e fracos se misturam para nao ter uma 'fase ruim' no fim."""
    import math
    vids = [v for v in lista_videos() if v["marca"] != "ruim"]
    if not vids:
        raise ValueError("Nenhum vídeo para embaralhar.")
    estilo = {m["rel"]: m["estilo"] for m in lista_musicas()}
    vmax = max([views_conversa(v["conversa"]) for v in vids] + [1])
    def forca(v):
        f = math.log1p(views_conversa(v["conversa"])) / math.log1p(vmax)
        return f + (0.6 if v["marca"] == "bom" else 0)
    n_capas = len({v["capa"] or v["pasta"] for v in vids})
    n_convs = len({v["conversa"] or v["rel"] for v in vids})
    janela = max(2, min(n_capas * 2, n_convs - 1))  # quantos posts ate a mesma conversa poder voltar
    resto, feita = list(vids), []
    while resto:
        def nota(v):
            n = forca(v) + random.random() * 0.35
            recentes = feita[::-1]
            for dist, u in enumerate(recentes[:janela], 1):
                if (v["conversa"] or v["rel"]) == (u["conversa"] or u["rel"]):
                    n -= 2.0 + 6.0 / dist
            if recentes:
                u = recentes[0]
                if (v["capa"] or v["pasta"]) == (u["capa"] or u["pasta"]):
                    n -= 4
                if estilo.get(v["musica"]) and estilo.get(v["musica"]) == estilo.get(u["musica"]):
                    n -= 0.25
            for dist, u in enumerate(recentes[:4], 1):
                if v["musica"] and v["musica"] == u["musica"]:
                    n -= 3.0 / dist
            # posts seguintes do mesmo "bloco de capa" muito perto tambem cansam
            if len(recentes) > 1 and (v["capa"] or v["pasta"]) == (recentes[1]["capa"] or recentes[1]["pasta"]):
                n -= 0.8
            return n
        v = max(resto, key=nota)
        resto.remove(v)
        feita.append(v)
    dados.setdefault("ordem", {})[dados["perfil"]] = [v["rel"] for v in feita]
    atividade("voce", f"Embaralhou {len(feita)} vídeo(s) na ordem de postagem")
    return {"ok": True, "n": len(feita)}


def lista_biblioteca():
    out = []
    for pasta, titulo in BIBLIOTECA:
        d = BASE / pasta
        itens = []
        for f in sorted(d.glob("*.mp4")) if d.exists() else []:
            nome = f.stem
            pin = re.search(r"_pin_(\d+)$", nome)
            ig = re.search(r"_([A-Za-z0-9_-]{11})$", nome)
            link = (f"https://www.pinterest.com/pin/{pin.group(1)}/" if pin else
                    f"https://www.instagram.com/reel/{ig.group(1)}/" if ig else "")
            itens.append({"rel": rel(f), "nome": nome, "link": link, "mb": round(f.stat().st_size / 1e6, 1),
                          **{k: dados["videos"].get(rel(f), {}).get(k, False) for k in ("fav", "usado", "lixo")},
                          "nota": dados["videos"].get(rel(f), {}).get("nota", "")})
        out.append({"pasta": pasta, "titulo": titulo, "itens": itens})
    return out


AGENDAMENTOS = SIS / "agendamentos.json"


def marcar_postado(rels, sim=True, msg=None):
    """postado=True: sai dos prontos e vai para Postados; False: volta para os prontos."""
    n = 0
    for r in rels:
        v = dados["videos"].setdefault(r, {})
        if sim:
            v["postado"] = v.get("postado") or time.time()
            v.pop("separado", None)
        else:
            v.pop("postado", None)
        n += 1
    atividade("ok" if msg else "voce", msg or f"{'Marcou' if sim else 'Devolveu'} {n} vídeo(s) {'como postado(s)' if sim else 'para os prontos'}")
    return {"ok": True, "n": n}


def perfil_da_conta(conta):
    return next((p for p in dados["perfis"] if nome_pasta(p["nome"]).lower() == nome_pasta(conta).lower()), None)


def rel_pronto(conta, arquivo):
    """Video dos prontos que gerou 'Para postar/<conta>/<n> - <pasta> <nome>.mp4'."""
    pf = perfil_da_conta(conta)
    if not pf or not arquivo:
        return ""
    resto = re.sub(r"^\d+\s*-\s*", "", arquivo)
    pr = BASE / pf["prontos"]
    for f in pr.rglob("*.mp4") if pr.exists() else []:
        pasta = f.parent.relative_to(pr).as_posix() if f.parent != pr else ""
        if (f"{pasta} {f.name}" if pasta else f.name) == resto:
            return rel(f)
    return ""


LOTE = 8                 # quantos videos separar por conta quando o lote agendado inteiro ja foi postado
_trava_ag = threading.Lock()
_lote_pendente = set()   # contas cujo proximo lote ainda falta separar (tenta de novo no proximo minuto)


def ler_agendamentos():
    if not AGENDAMENTOS.exists():
        return []
    try:
        itens = json.loads(AGENDAMENTOS.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []
    return itens if isinstance(itens, list) else []


def verificar_agendados():
    """Roda a cada minuto (e a cada leitura de /api/agendados): o que ja passou do horario e ainda esta
    'agendado' vira 'postado' em agendamentos.json, o video vai para Postados no app e, quando a conta
    nao tem mais nada agendado nem separado, separa o proximo lote na pasta Para postar/<conta>."""
    if not _trava_ag.acquire(blocking=False):
        return []
    try:
        virou = []
        itens = ler_agendamentos()
        agora = time.strftime("%Y-%m-%d %H:%M")
        mudou = False
        for a in itens:
            if isinstance(a, dict) and a.get("status") == "agendado" and a.get("data") and \
                    f"{a.get('data')} {a.get('hora') or '00:00'}" <= agora:
                a["status"] = "postado"
                a["postado_em"] = datetime.now().astimezone().isoformat(timespec="seconds")
                virou.append(a)
                mudou = True
        if mudou:
            # outro processo so acrescenta itens: rele logo antes de gravar e aplica so as mudancas de status
            atual = ler_agendamentos()
            chave_ag = lambda a: (a.get("conta"), a.get("arquivo"), a.get("data"), a.get("hora"))  # noqa: E731
            feitos = {chave_ag(a): a for a in virou}
            for a in atual:
                if isinstance(a, dict) and a.get("status") == "agendado" and chave_ag(a) in feitos:
                    a["status"], a["postado_em"] = "postado", feitos[chave_ag(a)]["postado_em"]
            tmp = AGENDAMENTOS.with_name(AGENDAMENTOS.name + ".tmp")
            tmp.write_text(json.dumps(atual, ensure_ascii=False, indent=1), encoding="utf-8")
            os.replace(tmp, AGENDAMENTOS)
            itens = atual
            for conta in sorted({a.get("conta") for a in virou}):
                rels = [r for a in virou if a.get("conta") == conta and (r := rel_pronto(conta, a.get("arquivo")))]
                n = sum(1 for a in virou if a.get("conta") == conta)
                marcar_postado(rels, True, f"Instagram @{conta}: {n} reel(s) postado(s) no horário agendado")
                _lote_pendente.add(conta)
        for conta in sorted(_lote_pendente):
            if any(isinstance(a, dict) and a.get("conta") == conta and a.get("status") == "agendado" for a in itens):
                continue
            try:
                separar_proximo_lote(conta)
            except Exception as e:  # noqa: BLE001
                atividade("erro", f"Não consegui separar o próximo lote de @{conta}: {e}")
            _lote_pendente.discard(conta)
        return virou
    finally:
        _trava_ag.release()


def separar_proximo_lote(conta):
    """Mesmo que separar + 'Atualizar pasta' na mao: os proximos LOTE da ordem de postagem da conta."""
    pf = perfil_da_conta(conta)
    if not pf:
        raise ValueError(f"nenhum perfil com o nome {conta}")
    vids = lista_videos(pf=pf)
    if any(v["separado"] for v in vids):
        return  # ainda tem lote separado esperando ser agendado
    ocupados = {t.get("saida_rel") for t in fila if t["status"] in ("fila", "rodando")}
    por_rel = {v["rel"]: v for v in vids}
    ordem = [r for r in dados.get("ordem", {}).get(pf["id"], []) if r in por_rel]
    proximos = [r for r in ordem if por_rel[r]["marca"] != "ruim" and r not in ocupados][:LOTE]
    if not proximos:
        atividade("erro", f"@{conta}: o lote agendado foi todo postado, mas não há mais vídeos na ordem de postagem. Embaralhe ou crie mais.")
        return
    t0 = time.time()
    for i, r in enumerate(proximos):
        dados["videos"].setdefault(r, {})["separado"] = t0 + i * 1e-3
    r = atualizar_pasta_postar(pf)
    atividade("ok", f"@{conta}: lote postado, separei os próximos {r['n']} vídeo(s) em {r['pasta']}"
              + (f" (só havia {len(proximos)} na ordem)" if len(proximos) < LOTE else ""))


# ----- Bot do TikTok no S20 (_sistema/tiktok): roda as sessões do dia nos horários sorteados -----
sys.path.insert(0, str(SIS / "tiktok"))
import tiktok_bot as tt  # noqa: E402
tt_proc = [None]


def tt_rodando():
    pr = tt_proc[0]
    return bool(pr and pr.poll() is None)


def tt_iniciar(conta, minutos=None, i=None):
    if tt_rodando():
        raise ValueError("O bot já está rodando uma conta. Espere terminar ou pare.")
    args = [sys.executable, str(SIS / "tiktok" / "tiktok_bot.py"), conta] + ([str(minutos)] if minutos else [])
    tt_proc[0] = subprocess.Popen(args, cwd=str(SIS / "tiktok"), creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if i is not None:
        tt.marcar(i, "rodando")
        def fim(pr=tt_proc[0], i=i):
            tt.marcar(i, "feito" if pr.wait() == 0 else "erro")
        threading.Thread(target=fim, daemon=True).start()
    return {"ok": True}


def vigiar_tiktok():
    while True:
        try:
            if tt.config()["ligado"] and not tt_rodando():
                prox = tt.proxima()
                if prox:
                    i, s = prox
                    tt_iniciar(s["conta"], s["min"], i)
        except Exception as e:  # noqa: BLE001
            print("vigiar_tiktok:", e, file=sys.stderr)
        time.sleep(30)


def tt_ver():
    return {"config": tt.config(), "estado": tt.planejar(), "rodando": tt_rodando()}


def tt_parar():
    pr = tt_proc[0]
    if pr and pr.poll() is None:
        subprocess.run(["taskkill", "/PID", str(pr.pid), "/T", "/F"], capture_output=True,
                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    tt.status()
    tt.logar("Você parou o bot")
    try:
        tt.sh("input", "keyevent", "KEYCODE_HOME")
    except Exception:  # noqa: BLE001
        pass
    return {"ok": True}


def vigiar_agendados():
    while True:
        try:
            verificar_agendados()
        except Exception as e:  # noqa: BLE001
            print("verificar_agendados:", e, file=sys.stderr)
        time.sleep(60)


def video_postar(conta, arquivo):
    """Acha o mp4 de um post agendado: na pasta Para postar/<conta>, nos antigos de _arquivo ou nos prontos
    (o nome em Para postar e '<n> - <pasta> <nome>.mp4'). Devolve o caminho relativo ou ''."""
    if not arquivo:
        return ""
    cands = [BASE / "Para postar" / conta / arquivo]
    antigos = BASE / "_arquivo" / "para postar antigos" / conta
    if antigos.exists():
        cands += sorted(antigos.glob(f"*/{glob_seguro(arquivo)}"), reverse=True)
    for f in cands:
        if f.is_file():
            return rel(f)
    resto = re.sub(r"^\d+\s*-\s*", "", arquivo)
    return _indice_prontos().get(resto, "")


_idx_prontos = {"t": 0.0, "mapa": {}}


def _indice_prontos():
    """'<pasta> <arquivo>.mp4' -> caminho relativo, de todos os perfis (refeito a cada 15 s, em vez de varrer as pastas por post)."""
    if time.time() - _idx_prontos["t"] > 15:
        mapa = {}
        for p in dados["perfis"]:
            pr = BASE / p["prontos"]
            for f in pr.rglob("*.mp4") if pr.exists() else []:
                pasta = f.parent.relative_to(pr).as_posix() if f.parent != pr else ""
                mapa.setdefault(f"{pasta} {f.name}" if pasta else f.name, rel(f))
        _idx_prontos.update(t=time.time(), mapa=mapa)
    return _idx_prontos["mapa"]


def glob_seguro(nome):
    return re.sub(r"([\[\]*?])", r"[\1]", nome)


AUTOMACOES = SIS / "automacoes.json"


def lista_automacoes():
    """Tarefas agendadas do Claude (agendar reels, conferir posts). Lido do arquivo a cada pedido:
    as proprias tarefas escrevem nele no comeco e no fim de cada execucao."""
    try:
        d = json.loads(AUTOMACOES.read_text(encoding="utf-8")) if AUTOMACOES.exists() else {}
    except (json.JSONDecodeError, OSError):
        return {"tarefas": [], "erro_leitura": True}
    ts = d.get("tarefas") if isinstance(d, dict) else None
    return {"tarefas": [t for t in ts or [] if isinstance(t, dict)]}


INTERACOES = SIS / "bot_dm" / "interacoes.json"


def lista_interacoes():
    """Comentários com "teste" e conversas da DM de todas as contas juntas (aba Interações).
    O bot_dm escreve o arquivo a cada rodada (tarefa de 15 em 15 min)."""
    try:
        d = json.loads(INTERACOES.read_text(encoding="utf-8")) if INTERACOES.exists() else {}
    except (json.JSONDecodeError, OSError):
        d = {}
    nossas = {pf["nome"] for pf in dados["perfis"]} | set(d.get("contas") or {})
    msgs = [m for m in (d.get("mensagens") or {}).values()
            if isinstance(m, dict) and not m.get("sumiu") and m.get("usuario") not in nossas]  # conversa entre contas nossas = teste
    msgs.sort(key=lambda m: m.get("quando") or 0, reverse=True)
    na_dm = {(m.get("conta"), m.get("usuario")): m for m in msgs}
    coms = []
    for cid, c in (d.get("comentarios") or {}).items():
        if not isinstance(c, dict):
            continue
        m = na_dm.get((c.get("conta"), c.get("usuario")))
        coms.append({**c, "id": cid, "dm": {k: m.get(k) for k in ("de_mim", "ultima", "quando")} if m else None})
    coms.sort(key=lambda c: c.get("quando") or c.get("visto_em") or 0, reverse=True)
    return {"atualizado": d.get("atualizado") or 0, "contas": d.get("contas") or {},
            "comentarios": coms, "mensagens": msgs}


RODADA = SIS / "bot_dm" / "rodada.json"
bot_proc = [None]


def bot_status():
    """Rodada rápida do bot de DM (botão em Interações): progresso e fim previsto."""
    try:
        d = json.loads(RODADA.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        d = {}
    pr = bot_proc[0]
    vivo = bool(pr and pr.poll() is None)
    if not vivo and d.get("pid") and not d.get("acabou"):  # servidor religou no meio: confere o processo pelo pid
        try:
            import psutil
            vivo = psutil.pid_exists(d["pid"]) and "python" in psutil.Process(d["pid"]).name().lower()
        except Exception:  # noqa: BLE001
            vivo = False
    d["rodando"] = vivo
    d["agora"] = time.time()
    return d


def bot_rodar():
    if bot_status()["rodando"]:
        raise ValueError("O bot já está rodando.")
    RODADA.unlink(missing_ok=True)
    bot_proc[0] = subprocess.Popen([sys.executable, str(SIS / "bot_dm" / "bot_dm.py"), "--rapido", "--ler"],
                                   cwd=str(SIS / "bot_dm"), creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    atividade("voce", "Rodou a leitura do bot em todas as contas")
    return {"ok": True}


CAPAS_ST = AQUI / "capas_status.json"
capas_proc = [None]


def capas_status():
    """Geração de capas no Gemini (tela Modelos: arrastar a foto da modelo)."""
    try:
        d = json.loads(CAPAS_ST.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        d = {}
    pr = capas_proc[0]
    d["rodando"] = bool(pr and pr.poll() is None)
    d["falha"] = d.pop("erro", "")  # "erro" na resposta faz o app achar que a chamada falhou
    return d


def chrome_capas_aberto():
    """Chrome do perfil FIDEStu/gemini (o das capas) aberto fora da geração, ex.: janela de login."""
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-Command",
                            "(Get-CimInstance Win32_Process -Filter \"Name='chrome.exe'\" | Where-Object { $_.CommandLine -like '*FIDEStu\\gemini*' }).Count"],
                           capture_output=True, text=True, timeout=15, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        return int((r.stdout or "0").strip() or 0) > 0
    except Exception:  # noqa: BLE001
        return False


def capas_parar():
    pr = capas_proc[0]
    if pr and pr.poll() is None:
        subprocess.run(["taskkill", "/PID", str(pr.pid), "/T", "/F"], capture_output=True,
                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    try:
        d = json.loads(CAPAS_ST.read_text(encoding="utf-8"))
        d.update(acabou=1, erro="Você parou a geração.")
        CAPAS_ST.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    except (OSError, ValueError):
        pass
    atividade("voce", "Parou a geração de capas")
    return {"ok": True}


def capas_gerar(p):
    if capas_status()["rodando"]:
        raise ValueError("Já tem capas sendo geradas. Espere terminar.")
    pf = next((x for x in dados["perfis"] if x["id"] == p.get("perfil")), None)
    if not pf:
        raise ValueError("Escolha o perfil da modelo.")
    import base64, urllib.request
    if chrome_capas_aberto():
        raise ValueError("O Chrome das capas está aberto (janela de login). Feche ele e clique em Gerar de novo.")
    if p.get("rel"):  # gerar de novo com a foto da modelo que já está salva
        dado = caminho(p["rel"]).read_bytes()
    elif p.get("b64"):
        dado = base64.b64decode(p["b64"].split(",", 1)[-1])
    elif p.get("url"):
        req = urllib.request.Request(p["url"], headers={"User-Agent": "Mozilla/5.0"})
        dado = urllib.request.urlopen(req, timeout=30).read()
    else:
        raise ValueError("Solte uma foto.")
    if len(dado) < 5000:
        raise ValueError("Essa imagem é muito pequena. Abra o pin e arraste a foto grande.")
    modelo = BASE / pf["capas"][1]
    modelo.mkdir(parents=True, exist_ok=True)
    if p.get("rel"):  # mesma foto de antes: não cria cópia nova
        ref = caminho(p["rel"])
    else:
        ref = modelo / f"referencia_{time.strftime('%Y%m%d_%H%M%S')}.jpg"
        ref.write_bytes(dado)
    CAPAS_ST.unlink(missing_ok=True)
    capas_proc[0] = subprocess.Popen([sys.executable, str(AQUI / "gerar_capas.py"), str(ref), str(BASE / pf["capas"][0]), str(CAPAS_ST)],
                                     cwd=str(AQUI), creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    atividade("voce", f"Mandou gerar as capas da modelo do perfil {pf['nome']}")
    return {"ok": True, "perfil": pf["nome"]}


def capas_login():
    subprocess.Popen([sys.executable, str(AQUI / "gerar_capas.py"), "--login"], cwd=str(AQUI),
                     creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    return {"ok": True}


def interacoes_pendentes():
    try:
        d = json.loads(INTERACOES.read_text(encoding="utf-8")) if INTERACOES.exists() else {}
        nossas = {pf["nome"] for pf in dados["perfis"]} | set(d.get("contas") or {})
        return sum(1 for m in (d.get("mensagens") or {}).values()
                   if not m.get("de_mim") and not m.get("sumiu") and m.get("usuario") not in nossas
                   and m.get("conta") == perfil()["nome"])  # badge do menu = só o perfil em uso
    except (json.JSONDecodeError, OSError, AttributeError):
        return 0


def lista_agendados(com_video=True):
    """Posts agendados no Instagram (Meta Business Suite). Lido do arquivo a cada pedido:
    outra sessao do Claude escreve nele enquanto agenda."""
    verificar_agendados()
    itens = ler_agendamentos()
    agora = time.strftime("%Y-%m-%d %H:%M")
    achados = {}
    out = []
    for i, a in enumerate(itens if isinstance(itens, list) else []):
        if not isinstance(a, dict):
            continue
        conta, arq = str(a.get("conta") or ""), str(a.get("arquivo") or "")
        quando = f"{a.get('data', '')} {a.get('hora', '')}"
        status = a.get("status") or "agendado"
        if status == "agendado" and a.get("data") and quando <= agora:
            status = "postado"
        if com_video and (conta, arq) not in achados:
            achados[(conta, arq)] = video_postar(conta, arq)
        out.append({**a, "i": i, "conta": conta, "arquivo": arq, "status": status, "rel": achados.get((conta, arq), "")})
    out.sort(key=lambda a: (a["conta"], str(a.get("data", "")), str(a.get("hora", ""))))
    return out


# ---------------- miniaturas e previa ----------------
def miniatura(r, t, w):
    f = caminho(r)
    h = hashlib.md5(f"{r}|{f.stat().st_mtime}|{t}|{w}".encode()).hexdigest()
    CACHE.mkdir(parents=True, exist_ok=True)
    out = CACHE / f"{h}.jpg"
    if not out.exists():
        if f.suffix.lower() in IMG:
            from PIL import Image
            im = Image.open(f).convert("RGB")
            im.thumbnail((w, w * 2))
            im.save(out, quality=85)
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(f), "-frames:v", "1",
                            "-vf", f"scale={w}:-2", "-q:v", "4", str(out)], creationflags=SEM_JANELA)
            if not out.exists():
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-frames:v", "1",
                                "-vf", f"scale={w}:-2", "-q:v", "4", str(out)], creationflags=SEM_JANELA)
    return out


def previa(capa, legenda):
    """Primeiro quadro da intro exatamente como vai sair (mesmo corte e mesma legenda do montar.py)."""
    sys.path.insert(0, str(SIS))
    import montar
    from PIL import Image
    linhas = [l.strip() for l in legenda.replace("\n", "|").split("|") if l.strip()]
    im = Image.open(caminho(capa)).convert("RGB")
    esc = max(montar.W / im.width, montar.H / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x, y = (im.width - montar.W) // 2, (im.height - montar.H) // 2
    im = im.crop((x, y, x + montar.W, y + montar.H)).convert("RGBA")
    CACHE.mkdir(parents=True, exist_ok=True)
    leg = CACHE / f"leg_{threading.get_ident()}.png"
    montar.legenda_png(linhas, leg)
    im.alpha_composite(Image.open(leg))
    im = im.convert("RGB").resize((540, 960), Image.LANCZOS)
    import io
    b = io.BytesIO()
    im.save(b, "JPEG", quality=88)
    return b.getvalue()


# ---------------- fila ----------------
fila = []          # trabalhos (dicts)
proc_ativos = {}   # id -> Popen
seq = [0]


def novo_trabalho(**kw):
    seq[0] += 1
    t = {"id": seq[0], "status": "fila", "etapa": "Na fila", "progresso": 0, "criado": time.time(), "erro": "", **kw}
    with trava:
        fila.append(t)
    return t


def proxima_saida(pasta, k):
    pasta.mkdir(parents=True, exist_ok=True)
    nums = [int(m.group(1)) for f in pasta.glob("*.mp4") if (m := re.match(r"^(\d+)_", f.name))]
    reservados = [int(m.group(1)) for t in fila if t.get("saida") and Path(t["saida"]).parent == pasta
                  and (m := re.match(r"^(\d+)_", Path(t["saida"]).name))]
    n = max(nums + reservados + [0]) + 1
    return pasta / f"{n:02d}_{k}.mp4"


def rodar_video(t):
    saida = Path(t["saida"])
    tmp = saida.with_name(saida.stem + ".tmp.mp4")
    musica = t["musica"]
    if musica not in ("original",) and (BASE / musica).exists():
        musica = str(BASE / musica)
    cmd = [str(PY), str(MONTAR), "--foto", str(caminho(t["capa"])), "--recorte", str(caminho(t["conversa"])),
           "--legenda", t["legenda"], "--musica", musica, "--saida", str(tmp),
           "--dur", str(dados["config"]["dur"]), "--zoom", str(dados["config"]["zoom"]),
           "--fim", dados["config"].get("fim", ""), "--fim-dur", str(dados["config"].get("fim_dur", 1.2))]
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    p = subprocess.Popen(cmd, cwd=BASE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                         encoding="utf-8", errors="replace", creationflags=SEM_JANELA, env=env)
    proc_ativos[t["id"]] = p
    passos = {"1/3": (20, "Fazendo a intro"), "2/3": (50, "Juntando com a conversa"),
              "baixando": (60, "Baixando a música"), "3/3": (75, "Colocando a música")}
    ultimo = ""
    for linha in p.stdout:
        ultimo = linha.strip() or ultimo
        for k, (pc, txt) in passos.items():
            if k in linha:
                t["progresso"], t["etapa"] = pc, txt
    p.wait()
    proc_ativos.pop(t["id"], None)
    if t["status"] == "cancelado":
        tmp.unlink(missing_ok=True)
        return
    if p.returncode or not tmp.exists():
        tmp.unlink(missing_ok=True)
        raise RuntimeError(ultimo or "falhou")
    os.replace(tmp, saida)
    m = musica if musica == "original" else (rel(musica) if Path(musica).exists() else
                                              next((x["rel"] for x in lista_musicas() if x["nome"] == re.sub(r'[\\/:*?"<>|]', "", t["musica"]).strip()), t["musica"]))
    antigo = dados["videos"].get(rel(saida), {})
    # mantem o que ja tinha (postado, nota, favorito...) e atualiza o que foi montado
    dados["videos"][rel(saida)] = {**antigo, "capa": t["capa"], "conversa": t["conversa"], "legenda": t["legenda"],
                                   "musica": m, "criado": time.time(), "marca": "" if t.get("refazer") else antigo.get("marca", "")}
    if t.get("refazer"):
        dados["videos"][rel(saida)]["refeito"] = time.time()
    atividade("ok", f"Vídeo {'refeito' if t.get('refazer') else 'pronto'}: {sem_prefixo(rel(saida))}")


def rodar_musica(t):
    sys.path.insert(0, str(SIS))
    import montar
    t["progresso"], t["etapa"] = 30, "Procurando no YouTube"
    p = subprocess.run([str(PY), "-c", f"import sys;sys.path.insert(0,{str(SIS)!r});import montar;print(montar.musica_por_nome({t['nome']!r}))"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=SEM_JANELA,
                       env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    if p.returncode:
        raise RuntimeError((p.stderr.strip().splitlines() or ["não achou"])[-1])
    arq = Path(p.stdout.strip().splitlines()[-1])
    dados["musicas"][rel(arq)] = {"estilo": t.get("estilo", "outro"), "ativa": True}
    atividade("ok", f"Música baixada: {arq.stem}")


def trabalhador():
    while True:
        t = None
        with trava:
            rodando = sum(1 for x in fila if x["status"] == "rodando")
            if rodando < int(dados["config"].get("paralelo", 2)):
                t = next((x for x in fila if x["status"] == "fila"), None)
                if t:
                    t["status"], t["inicio"] = "rodando", time.time()
        if not t:
            time.sleep(0.4)
            continue
        try:
            (rodar_musica if t["tipo"] == "musica" else rodar_video)(t)
            if t["status"] != "cancelado":
                t["status"], t["progresso"], t["etapa"] = "ok", 100, "Pronto"
        except Exception as e:  # noqa: BLE001
            t["status"], t["erro"], t["etapa"] = "erro", str(e)[-300:], "Erro"
            atividade("erro", f"Falhou: {t.get('titulo', '')} ({str(e)[-120:]})")
        t["fim"] = time.time()
        salvar()


for _ in range(4):
    threading.Thread(target=trabalhador, daemon=True).start()


def gerar(p):
    capas = p.get("capas") or []
    conversas = p.get("conversas") or []
    if not capas or not conversas:
        raise ValueError("Escolha pelo menos uma capa e uma conversa.")
    banco = legendas()
    geral = list(banco.get("_geral", []))
    random.shuffle(geral)
    modo_m = p.get("musica_modo", "aleatoria")
    if modo_m == "aleatoria":
        estilos = set(p.get("estilos") or dados["config"]["estilos"])
        pool = [m["rel"] for m in lista_musicas() if m["ativa"] and (not estilos or m["estilo"] in estilos)]
        if not pool:
            raise ValueError("Nenhuma música ativa nesses estilos. Veja a tela Músicas.")
        random.shuffle(pool)
    criados = []
    nomes = {c["rel"]: c["nome"] for c in lista_capas()}
    for ci, capa in enumerate(capas):
        pasta = prontos_dir() / (p.get("pasta") or nomes.get(capa, Path(capa).stem))
        for ri, conv in enumerate(conversas):
            k = chave(conv)
            if isinstance(p.get("legendas"), dict) and conv in p["legendas"]:
                leg = p["legendas"][conv]  # legenda escolhida para essa conversa na tela Criar
            elif p.get("legenda_modo") == "fixa":
                leg = p.get("legenda", "")
            else:
                op = banco.get(k) or []
                if op:
                    leg = op[ci % len(op)]
                elif geral:
                    leg = geral[(ri + ci * len(conversas)) % len(geral)]
                else:
                    leg = ""
            if modo_m == "aleatoria":
                mus = pool[(ri + ci * 3) % len(pool)]
            elif modo_m == "original":
                mus = "original"
            else:
                mus = p.get("musica", "")
                if not mus:
                    raise ValueError("Escolha a música.")
            saida = proxima_saida(pasta, k)
            t = novo_trabalho(tipo="video", capa=capa, conversa=conv, legenda=leg.replace("\n", "|"), musica=mus,
                              saida=str(saida), saida_rel=rel(saida), titulo=f"{pasta.name} / {saida.name}")
            criados.append(t["id"])
    atividade("info", f"{len(criados)} vídeo(s) na fila")
    return {"ok": True, "n": len(criados)}


def refazer(p):
    r = p["rel"]
    meta = dados["videos"].get(r)
    if not meta or not meta.get("capa"):
        raise ValueError("Esse vídeo não tem os dados da montagem (foi feito antes do app).")
    leg = (p.get("legenda") if p.get("legenda") is not None else meta["legenda"]).replace("\n", "|")
    mus = p.get("musica") or meta["musica"]
    capa = p.get("capa") or meta["capa"]
    conv = p.get("conversa") or meta["conversa"]
    novo_trabalho(tipo="video", capa=capa, conversa=conv, legenda=leg, musica=mus, saida=str(caminho(r)), saida_rel=r,
                  titulo=f"Refazendo {Path(r).name}", refazer=True)
    atividade("voce", f"Pediu para refazer {sem_prefixo(r)}(legenda: {leg.replace('|', ' / ')}; música: {Path(mus).stem})")
    return {"ok": True}


def refazer_lote(p):
    """Refaz varios videos no formato atual (gancho final etc.). legenda: 'manter' ou 'nova' (do banco)."""
    rels = p.get("rels") or []
    if not rels:
        raise ValueError("Selecione pelo menos um vídeo.")
    nova = p.get("legenda") == "nova"
    banco = legendas()
    geral = list(banco.get("_geral", []))
    usadas = {}  # conversa -> quantas ja trocadas, para variar entre videos da mesma conversa
    n, pulados = 0, []
    for r in rels:
        meta = dados["videos"].get(r)
        if not meta or not meta.get("capa") or not caminho(r).exists():
            pulados.append(Path(r).name)
            continue
        leg = meta["legenda"]
        if nova:
            k = chave(meta["conversa"])
            op = [x for x in (banco.get(k) or geral) if x.replace("\n", "|") != leg] or banco.get(k) or geral
            if op:
                i = usadas.get(k, 0)
                usadas[k] = i + 1
                leg = op[i % len(op)].replace("\n", "|")
        novo_trabalho(tipo="video", capa=meta["capa"], conversa=meta["conversa"], legenda=leg, musica=meta["musica"],
                      saida=str(caminho(r)), saida_rel=r, titulo=f"Refazendo {sem_prefixo(r)}", refazer=True)
        if p.get("separar", True):
            meta["separado"] = meta.get("separado") or time.time()
        n += 1
    atividade("voce", f"Pediu para refazer {n} vídeo(s) no formato novo ({'legenda nova' if nova else 'mesma legenda'})")
    return {"ok": True, "n": n, "pulados": pulados}


def pasta_postar(pf=None):
    return BASE / "Para postar" / nome_pasta((pf or perfil())["nome"])


def atualizar_pasta_postar(pf=None):
    """Deixa 'Para postar/<conta>' so com os videos separados do perfil atual (ou de pf), numerados na ordem de postar,
    mais 'legenda do post.txt'. O que estava la antes vai para _arquivo (nada e apagado)."""
    vids = [v for v in lista_videos(pf=pf) if v["separado"]]
    if not vids:
        raise ValueError("Nenhum vídeo separado para postar.")
    ocupados = {t.get("saida_rel") for t in fila if t["status"] in ("fila", "rodando")}
    esperando = [v["nome"] for v in vids if v["rel"] in ocupados]
    if esperando:
        raise ValueError(f"Espere terminar de refazer {len(esperando)} vídeo(s) antes de atualizar a pasta.")
    vids.sort(key=lambda v: (v["ordem"] or 1e9, v["separado"]))
    destino = pasta_postar(pf)
    destino.mkdir(parents=True, exist_ok=True)
    velhos = [f for f in destino.iterdir() if f.is_file()]
    if velhos:
        arq = BASE / "_arquivo" / "para postar antigos" / destino.name / time.strftime("%Y-%m-%d %H-%M-%S")
        arq.mkdir(parents=True, exist_ok=True)
        for f in velhos:
            shutil.move(str(f), str(arq / f.name))
    c = dados["config"]
    textos = []
    for i, v in enumerate(vids, 1):
        nome = f"{i} - {v['pasta'] + ' ' if v['pasta'] else ''}{v['nome']}.mp4"
        shutil.copy2(caminho(v["rel"]), destino / nome)
        gancho = (v["legenda"] or "").replace("|", " ")
        corpo = (c.get("post_texto") or "").replace("{gancho}", gancho)
        textos.append((i, "\n\n".join(x for x in (corpo, c.get("post_hashtags") or "") if x.strip())))
    if len({t for _, t in textos}) == 1:
        txt = textos[0][1]
    else:
        txt = "\n\n".join(f"--- Vídeo {i} ---\n{t}" for i, t in textos)
    (destino / "legenda do post.txt").write_text(txt + "\n", encoding="utf-8")
    atividade("voce", f"Atualizou a pasta Para postar/{destino.name} com {len(vids)} vídeo(s)")
    return {"ok": True, "n": len(vids), "pasta": rel(destino), "antigos": len(velhos)}


def mover_para_arquivo(r, sub):
    f = caminho(r)
    destino = BASE / "_arquivo" / sub / f.name
    destino.parent.mkdir(parents=True, exist_ok=True)
    if destino.exists():
        destino = destino.with_name(f"{f.stem}_{int(time.time())}{f.suffix}")
    shutil.move(str(f), str(destino))
    return rel(destino)


def estado():
    vids = lista_videos()
    convs = lista_conversas()
    return {
        "config": dados["config"],
        "perfil": perfil(), "perfis": dados["perfis"], "pasta_postar": rel(pasta_postar()) if pasta_postar().exists() else "",
        "fila": [{k: v for k, v in t.items()} for t in fila][-300:],
        "atividade": dados["atividade"][:40],
        "automacoes": lista_automacoes()["tarefas"],
        "agendados": [{k: a.get(k, "") for k in ("i", "conta", "arquivo", "data", "hora", "status", "criado_em", "postado_em")}
                      for a in lista_agendados(False)],
        "stats": {
            "videos": len(vids), "separados": sum(1 for v in vids if v["separado"]), "postados": len(lista_videos(True)), "bons": sum(1 for v in vids if v["marca"] == "bom"),
            "ruins": sum(1 for v in vids if v["marca"] == "ruim"),
            "capas": len(lista_capas()), "conversas": sum(1 for c in convs if c["ativa"]),
            "conversas_total": len(convs), "musicas": len(lista_musicas()),
            "rodando": sum(1 for t in fila if t["status"] == "rodando"),
            "na_fila": sum(1 for t in fila if t["status"] == "fila"),
            "interacoes": interacoes_pendentes(),
            "aprovar": len(list(PARA_APROVAR.glob("*.mp4"))) if PARA_APROVAR.exists() else 0,
        },
    }


# ---------------- http ----------------
class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def _arquivo(self, f, tipo=None, cache=False):
        f = Path(f)
        tam = f.stat().st_size
        tipo = tipo or mimetypes.guess_type(f.name)[0] or "application/octet-stream"
        ini, fim = 0, tam - 1
        rng = self.headers.get("Range")
        if rng and (m := re.match(r"bytes=(\d*)-(\d*)", rng)):
            if m.group(1):
                ini = int(m.group(1))
                fim = int(m.group(2)) if m.group(2) else tam - 1
            else:
                ini = tam - int(m.group(2))
            fim = min(fim, tam - 1)
            self.send_response(206)
            self.send_header("Content-Range", f"bytes {ini}-{fim}/{tam}")
        else:
            self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(fim - ini + 1))
        self.send_header("Cache-Control", "max-age=3600" if cache else "no-cache")
        self.end_headers()
        try:
            with open(f, "rb") as fh:
                fh.seek(ini)
                falta = fim - ini + 1
                while falta > 0:
                    b = fh.read(min(1 << 16, falta))
                    if not b:
                        break
                    self.wfile.write(b)
                    falta -= len(b)
        except (ConnectionError, OSError):
            pass

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        q = dict(urllib.parse.parse_qsl(u.query))
        caminho_url = urllib.parse.unquote(u.path)
        try:
            if caminho_url == "/" or caminho_url == "/index.html":
                return self._arquivo(WEB / "index.html", "text/html; charset=utf-8")
            if caminho_url.startswith("/web/"):
                f = (WEB / caminho_url[5:]).resolve()
                if WEB.resolve() in f.parents and f.exists():
                    return self._arquivo(f)
                return self._json({"erro": "não achei"}, 404)
            if caminho_url.startswith("/media/"):
                return self._arquivo(caminho(caminho_url[7:]))
            if caminho_url == "/api/thumb":
                return self._arquivo(miniatura(q["f"], float(q.get("t", 1.5)), int(q.get("w", 320))), "image/jpeg", cache=True)
            if caminho_url == "/api/capas/modelo":  # aba Modelos: foto de referência + capas de um perfil
                pf = next((x for x in dados["perfis"] if x["id"] == q.get("perfil")), None)
                if not pf:
                    return self._json({"ref": "", "capas": []})
                cap, mod = BASE / pf["capas"][0], BASE / pf["capas"][1]
                imgs = lambda d: sorted((f for f in d.glob("*") if f.suffix.lower() in IMG), key=lambda f: f.stat().st_mtime) if d.exists() else []
                refs = imgs(mod)
                return self._json({"ref": rel(refs[-1]) if refs else "", "capas": [rel(f) for f in reversed(imgs(cap))]})
            if caminho_url == "/api/ping":
                ultimo_ping[0] = time.time()
                return self._json({"ok": True, "app": "estudio", "versao": versao()})
            rotas = {"/api/estado": estado, "/api/capas": lista_capas, "/api/conversas": lista_conversas,
                     "/api/musicas": lista_musicas, "/api/videos": lista_videos, "/api/postados": lambda: [v for pf in dados["perfis"] for v in lista_videos(True, pf)], "/api/legendas": legendas,
                     "/api/biblioteca": lista_biblioteca, "/api/chat": chat.ver, "/api/agendados": lista_agendados,
                     "/api/automacoes": lista_automacoes, "/api/aprovar": lista_aprovar, "/api/contas": lista_contas,
                     "/api/chat/conta": chat.conta, "/api/celular": celular.estado, "/api/ugc": ugc.ver, "/api/interacoes": lista_interacoes, "/api/bot": bot_status, "/api/capas/status": capas_status, "/api/tiktok": tt_ver}
            if caminho_url in rotas:
                return self._json(rotas[caminho_url]())
            self._json({"erro": "não achei"}, 404)
        except Exception as e:  # noqa: BLE001
            self._json({"erro": str(e)}, 500)

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        p = json.loads(self.rfile.read(n) or b"{}") if n else {}
        u = urllib.parse.urlparse(self.path).path
        try:
            if u == "/api/previa":
                b = previa(p["capa"], p.get("legenda", ""))
                self.send_response(200)
                self.send_header("Content-Type", "image/jpeg")
                self.send_header("Content-Length", str(len(b)))
                self.end_headers()
                return self.wfile.write(b)
            r = self.rota_post(u, p)
            self._json(r if r is not None else {"ok": True})
        except Exception as e:  # noqa: BLE001
            self._json({"erro": str(e)}, 400)

    def rota_post(self, u, p):
        if u == "/api/chat/entrar":
            return chat.entrar()
        if u == "/api/chat/sair":
            return chat.sair()
        if u == "/api/celular/abrir":
            return celular.abrir()
        if u == "/api/perfis/trocar":
            if p.get("id") not in {x["id"] for x in dados["perfis"]}:
                raise ValueError("Perfil não existe.")
            dados["perfil"] = p["id"]
            atividade("voce", f"Trocou para o perfil {perfil()['nome']}")
            return None
        if u == "/api/perfis/criar":
            return criar_perfil(p.get("nome", ""))
        if u == "/api/perfis/renomear":
            nome = nome_pasta(p.get("nome", ""))
            if not nome:
                raise ValueError("Escreva o nome do perfil.")
            alvo = next((x for x in dados["perfis"] if x["id"] == p.get("id")), None)
            if not alvo:
                raise ValueError("Perfil não existe.")
            antigo, alvo["nome"] = alvo["nome"], nome  # so o nome de exibicao; as pastas ficam onde estao
            atividade("voce", f"Renomeou o perfil {antigo} para {nome}")
            return None
        if u == "/api/perfis/remover":
            alvo = next((x for x in dados["perfis"] if x["id"] == p.get("id")), None)
            if not alvo:
                raise ValueError("Perfil não existe.")
            if alvo["id"] == dados["perfil"]:
                raise ValueError("Troque para outro perfil antes de tirar este da lista.")
            if len(dados["perfis"]) == 1:
                raise ValueError("Precisa ter pelo menos um perfil.")
            dados["perfis"].remove(alvo)  # so tira da lista; as pastas e arquivos ficam
            atividade("voce", f"Tirou o perfil {alvo['nome']} da lista (arquivos mantidos)")
            return None
        if u == "/api/capas/gerar":
            return capas_gerar(p)
        if u == "/api/tiktok/config":
            c = tt.config()
            c.update({k: p[k] for k in tt.PADRAO if k in p})
            tt.gravar(tt.CONFIG, c)
            if p.get("replanejar"):
                tt.planejar(forcar=True)
            elif "contas" in p or p.get("ligado"):
                tt.ajustar_plano()
            atividade("voce", f"Bot TikTok: {'ligou' if c['ligado'] else 'desligou'} / ajustou")
            return tt_ver()
        if u == "/api/tiktok/rodar":
            return tt_iniciar(p["conta"], p.get("minutos"))
        if u == "/api/tiktok/parar":
            return tt_parar()
        if u == "/api/capas/parar":
            return capas_parar()
        if u == "/api/capas/login":
            return capas_login()
        if u == "/api/bot/rodar":
            return bot_rodar()
        if u == "/api/gerar":
            return gerar(p)
        if u == "/api/videos/refazer":
            return refazer(p)
        if u == "/api/videos/refazer_lote":
            return refazer_lote(p)
        if u == "/api/videos/marcar":
            v = dados["videos"].setdefault(p["rel"], {})
            for k in ("marca", "nota", "fav", "usado", "lixo"):
                if k in p:
                    v[k] = p[k]
            for k, txt in (("fav", "favorito"), ("usado", "usado"), ("lixo", "lixo")):
                if k in p:
                    atividade("voce", f"{'Marcou' if p[k] else 'Desmarcou'} {Path(p['rel']).name} como {txt}")
            nome = sem_prefixo(p["rel"])
            if "marca" in p:
                atividade("voce", f"{'Aprovou' if p['marca'] == 'bom' else 'Reprovou' if p['marca'] == 'ruim' else 'Tirou a marca de'} {nome}")
            if p.get("nota"):
                atividade("voce", f"Nota em {nome}: {p['nota']}")
            salvar()
            return None
        if u == "/api/videos/postar":
            return marcar_postado(p.get("rels") or [], bool(p.get("postado", True)))
        if u == "/api/separados/marcar":
            sim, n = bool(p.get("separado", True)), 0
            for r in p.get("rels") or []:
                v = dados["videos"].setdefault(r, {})
                if sim:
                    v["separado"] = v.get("separado") or time.time()
                else:
                    v.pop("separado", None)
                n += 1
            atividade("voce", f"{'Separou' if sim else 'Tirou'} {n} vídeo(s) {'para postar' if sim else 'de Para postar'}")
            return {"ok": True, "n": n}
        if u == "/api/separados/pasta":
            return atualizar_pasta_postar()
        if u == "/api/videos/embaralhar":
            return ordem_postagem()
        if u == "/api/videos/remover_lote":
            n = 0
            for r in p.get("rels") or []:
                if caminho(r).exists():
                    mover_para_arquivo(r, "descartados/prontos")
                    dados["videos"].pop(r, None)
                    n += 1
            atividade("info", f"{n} vídeo(s) removido(s) (guardados em _arquivo/descartados/prontos)")
            return {"ok": True, "n": n}
        if u == "/api/videos/remover":
            novo = mover_para_arquivo(p["rel"], "descartados/prontos")
            dados["videos"].pop(p["rel"], None)
            atividade("info", f"Vídeo removido: {Path(p['rel']).name} (guardado em {novo})")
            return None
        if u == "/api/capas/salvar":
            dados["capas"].setdefault(p["rel"], {}).update({k: p[k] for k in ("nome", "ativa") if k in p})
            atividade("voce", f"Editou a capa {Path(p['rel']).name}: {p.get('nome', '')}{'' if p.get('ativa', True) else ' (escondida)'}")
            return None
        if u == "/api/capas/enviar":
            nome = re.sub(r'[\\/:*?"<>|]', "", p["nome"]).strip() or f"capa_{int(time.time())}.jpg"
            destino = pastas_capas()[0] / nome
            destino.parent.mkdir(exist_ok=True)
            while destino.exists():
                destino = destino.with_name(destino.stem + "_1" + destino.suffix)
            destino.write_bytes(base64.b64decode(p["dados"].split(",", 1)[-1]))
            atividade("info", f"Capa adicionada: {destino.name}")
            return {"rel": rel(destino)}
        if u == "/api/capas/remover":
            mover_para_arquivo(p["rel"], "capas_removidas")
            dados["capas"].pop(p["rel"], None)
            atividade("info", f"Capa removida: {Path(p['rel']).name}")
            return None
        if u == "/api/conversas/remover":
            if not caminho(p["rel"]).exists():
                raise ValueError("Conversa não encontrada.")
            mover_para_arquivo(p["rel"], "conversas_removidas")
            dados["conversas"].pop(p["rel"], None)
            atividade("voce", f"Removeu a conversa {chave(p['rel'])} (guardada em _arquivo/conversas_removidas)")
            return None
        if u == "/api/conversas/salvar":
            dados["conversas"].setdefault(p["rel"], {}).update({k: p[k] for k in ("ativa", "nota") if k in p})
            c = chave(p["rel"])
            if "ativa" in p:
                atividade("voce", f"{'Ativou' if p['ativa'] else 'Desativou'} a conversa {c}")
            if p.get("nota"):
                atividade("voce", f"Nota na conversa {c}: {p['nota']}")
            return None
        if u == "/api/musicas/salvar":
            dados["musicas"].setdefault(p["rel"], {}).update({k: p[k] for k in ("estilo", "ativa") if k in p})
            m = Path(p["rel"]).stem
            if "ativa" in p:
                atividade("voce", f"{'Colocou' if p['ativa'] else 'Tirou'} {m} {'no' if p['ativa'] else 'do'} sorteio")
            if "estilo" in p:
                atividade("voce", f"Mudou o estilo de {m} para {p['estilo']}")
            return None
        if u == "/api/musicas/baixar":
            if not p.get("nome", "").strip():
                raise ValueError("Escreva o nome da música.")
            novo_trabalho(tipo="musica", nome=p["nome"].strip(), estilo=p.get("estilo", "outro"),
                          titulo=f"Baixar música: {p['nome'].strip()}")
            return None
        if u == "/api/musicas/remover":
            mover_para_arquivo(p["rel"], "musicas_removidas")
            dados["musicas"].pop(p["rel"], None)
            atividade("info", f"Música removida: {Path(p['rel']).stem}")
            return None
        if u == "/api/legendas":
            banco = {k: [x for x in v if x.strip()] for k, v in p.items()}
            LEGENDAS.write_text(json.dumps(banco, ensure_ascii=False, indent=1), encoding="utf-8")
            atividade("voce", f"Salvou o banco de legendas ({sum(len(v) for v in banco.values())} legendas)")
            return None
        if u == "/api/config":
            c = dados["config"]
            c["dur"] = min(6.0, max(1.0, float(p.get("dur", c["dur"]))))
            c["zoom"] = min(0.15, max(0.0, float(p.get("zoom", c["zoom"]))))
            c["paralelo"] = min(4, max(1, int(p.get("paralelo", c["paralelo"]))))
            if "estilos" in p:
                c["estilos"] = list(p["estilos"])
            for k in ("fim", "post_texto", "post_hashtags"):
                if k in p:
                    c[k] = str(p[k])
            if "fim_dur" in p:
                c["fim_dur"] = min(4.0, max(0.5, float(p["fim_dur"])))
            atividade("voce", f"Mudou as configurações: intro {c['dur']}s, zoom {c['zoom']}, {c['paralelo']} ao mesmo tempo, estilos {', '.join(c['estilos'])}")
            return None
        if u == "/api/fila/limpar":
            with trava:
                fila[:] = [t for t in fila if t["status"] in ("fila", "rodando")]
            return None
        if u == "/api/fila/cancelar":
            for t in fila:
                if t["id"] == p["id"] and t["status"] in ("fila", "rodando"):
                    t["status"], t["etapa"] = "cancelado", "Cancelado"
                    pr = proc_ativos.get(t["id"])
                    if pr:
                        pr.kill()
            return None
        if u == "/api/ugc/novo":
            return ugc.novo(p.get("titulo", ""))
        if u == "/api/ugc/salvar":
            return ugc.salvar(p)
        if u == "/api/ugc/apagar":
            return ugc.apagar(p.get("id"))
        if u == "/api/ugc/chat":
            return ugc.enviar(p.get("id"), p.get("msg"))
        if u == "/api/ugc/parar":
            return ugc.parar()
        if u == "/api/ugc/video":
            return ugc.subir_video(p.get("id"), p.get("nome"), p.get("b64", ""))
        if u == "/api/ugc/aprovar":
            return ugc.aprovar(p.get("id"))
        if u == "/api/chat":
            return chat.enviar(p.get("msg"))
        if u == "/api/chat/parar":
            return chat.parar()
        if u == "/api/chat/nova":
            return chat.nova()
        if u == "/api/chat/abrir":
            return chat.abrir(p.get("id"))
        if u == "/api/chat/apagar":
            return chat.apagar(p.get("id"))
        if u == "/api/contas/abrir":
            return abrir_conta(p.get("conta"), p.get("onde", "perfil"), p.get("texto") or "")
        if u == "/api/aprovar":
            return aprovar(p.get("nomes") or [])
        if u == "/api/rejeitar":
            return rejeitar(p.get("nomes") or [])
        if u == "/api/abrir":
            f = caminho(p["rel"]) if p.get("rel") else BASE
            if f.is_file():
                subprocess.Popen(["explorer", "/select,", str(f)])
            else:
                os.startfile(str(f))
            return None
        raise ValueError("rota desconhecida")


def iniciar(porta):
    srv = ThreadingHTTPServer(("127.0.0.1", porta), H)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    threading.Thread(target=vigiar_agendados, daemon=True).start()
    threading.Thread(target=vigiar_tiktok, daemon=True).start()
    threading.Thread(target=_aquecer, daemon=True).start()
    return srv


def _aquecer():
    """Já calcula o estado ao ligar (a primeira tela abre rápido) e salva o cache de durações de tempos em tempos."""
    try:
        estado()
    except Exception:  # noqa: BLE001
        pass
    while True:
        _salvar_dur()
        time.sleep(10)


# ---------------- reinicio automatico ----------------
CODIGO = [AQUI / "servidor.py", AQUI / "chat.py", AQUI / "celular.py"]


def assinatura(arqs):
    return "|".join(str(f.stat().st_mtime_ns) for f in arqs if f.exists())


COD_INICIO = assinatura(CODIGO)


def versao():
    """Muda quando o codigo do servidor ou da interface muda: a janela recarrega sozinha."""
    return hashlib.md5((COD_INICIO + assinatura(sorted(WEB.glob("*.*")))).encode()).hexdigest()[:10]


_mudou_em = [0.0]


def precisa_reiniciar():
    """Codigo do servidor mudou (e parou de mudar ha 3 s) e nada esta rodando."""
    if assinatura(CODIGO) == COD_INICIO:
        _mudou_em[0] = 0.0
        return False
    if not _mudou_em[0]:
        _mudou_em[0] = time.time()
    return time.time() - _mudou_em[0] > 3 and not ocupado()


def reiniciar(srv, argv):
    """Fecha a porta e sobe um servidor novo com o codigo atualizado (a janela continua aberta)."""
    with chat.trava:  # garante que a ultima resposta do chat ja foi salva
        srv.shutdown()
        srv.server_close()
        subprocess.Popen([sys.executable, *argv], cwd=str(AQUI), creationflags=0x00000008 | 0x00000200 if os.name == "nt" else 0)
        os._exit(0)


def ocupado():
    return chat.ocupado() or ugc.ocupado() or any(t["status"] in ("fila", "rodando") for t in fila)
