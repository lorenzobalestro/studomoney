"""Bot comentário -> DM (grátis, roda no PC).

Quem comenta "teste" (qualquer jeito: TESTE, Teste!, teste...) nos reels
recentes de cada conta recebe uma DM com o texto aprovado.

Cada conta usa um perfil de navegador SEPARADO (pasta perfis/<conta>),
então as contas nunca se misturam.

Uso:
  python bot_dm.py --login conta1    abre o Chrome dessa conta pra você logar (uma vez)
  python bot_dm.py                   roda uma rodada em todas as contas logadas
  python bot_dm.py --conta conta1    roda só uma conta
  python bot_dm.py --seco            só mostra quem receberia, não manda nada
"""
import argparse
import json
import random
import re
import sys
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = Path(__file__).resolve().parent
import os
PERFIS = Path(os.environ["LOCALAPPDATA"]) / "FIDEStu" / "contas"  # mesmas pastas do app FIDE
ESTADO = BASE / "estado.json"
INTERACOES = BASE / "interacoes.json"   # lido pela aba "Interações" do app
LOG = BASE / "bot_dm.log"
CHROME = next((str(c) for c in [Path(os.environ.get("ProgramFiles", "")) / "Google/Chrome/Application/chrome.exe",
                                 Path(os.environ.get("ProgramFiles(x86)", "")) / "Google/Chrome/Application/chrome.exe",
                                 Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe"] if c.exists()),
              r"C:\Program Files\Google\Chrome\Application\chrome.exe")
APP_ID = "936619743392459"

# contas de cada PC: _sistema/contas.json (fora do git; modelo em contas.exemplo.json)
CONTAS = (json.loads((Path(__file__).resolve().parents[1] / "contas.json").read_text(encoding="utf-8")) if (Path(__file__).resolve().parents[1] / "contas.json").exists() else {}).get("instagram", {})

# Linhas da DM (cada item vira uma linha).
MENSAGEM = [
    "Já viu meu site na bio amg?",
]
# Resposta pública no comentário, depois que a DM foi.
RESPOSTA_COMENTARIO = "te chamei na dm amg!"

# NUNCA mandar link pela DM (o link fica só na bio).
assert not any(re.search(r"https?://|\.com|www\.", l) for l in MENSAGEM), "link na DM é proibido"

# Respostas automáticas DESLIGADAS (pedido do usuário em 2026-12-07): o bot só lê
# comentários e DMs pra aba Interações. Pra voltar a mandar DM/responder, mude pra True.
ENVIAR = False
PROGRESSO_ATIVO = False

REELS_OLHADOS = 24          # últimos posts/reels de cada conta
DIAS_MAX = 3                # só comentários dos últimos N dias
MAX_DMS_POR_RODADA = 8      # por conta, pra não chamar atenção
PAUSA_DM = (35, 90)         # segundos entre uma DM e outra


PROGRESSO = BASE / "rodada.json"   # rodada rápida (botão no app): progresso + previsão
PARALELO = 10                        # leitura (--ler): quantas contas ao mesmo tempo, cada uma no seu Chrome
SEG_CONTA, SEG_DM = 50, 25           # estimativa: abrir/ler uma conta, mandar uma DM


def progresso(**kw):
    try:
        d = json.loads(PROGRESSO.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        d = {}
    d.update(kw)
    falta = (d.get("contas_total", 0) - d.get("contas_feitas", 0)) * SEG_CONTA / d.get("paralelo", 1) +             max(0, d.get("dms_total", 0) - d.get("dms_feitas", 0)) * SEG_DM
    d["fim_previsto"] = time.time() + falta if not d.get("acabou") else d.get("acabou")
    tmp = PROGRESSO.with_suffix(".tmp")
    tmp.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    tmp.replace(PROGRESSO)


def log(msg):
    linha = f"{datetime.now():%Y-%m-%d %H:%M:%S} {msg}"
    print(linha)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(linha + "\n")


def carregar_estado():
    if ESTADO.exists():
        return json.loads(ESTADO.read_text(encoding="utf-8"))
    return {}


def salvar_estado(estado):
    ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=1), encoding="utf-8")


def eh_teste(texto):
    t = unicodedata.normalize("NFKD", texto or "").encode("ascii", "ignore").decode().lower()
    return re.search(r"\bteste\b", t) is not None


def janela_na_tela(conta):
    """O bot abre o Chrome escondido (-2400) e o Chrome grava essa posição no perfil;
    sem isso, quando você abre a conta pelo app a janela aparece fora da tela."""
    f = PERFIS / CONTAS[conta] / "Default" / "Preferences"
    try:
        pr = json.loads(f.read_text(encoding="utf-8"))
        wp = pr.get("browser", {}).get("window_placement") or {}
        if wp.get("left", 0) < 0 or wp.get("top", 0) < 0:
            wp.update({"left": 60, "top": 30, "right": 1360, "bottom": 980, "maximized": False})
            pr["browser"]["window_placement"] = wp
            f.write_text(json.dumps(pr, ensure_ascii=False), encoding="utf-8")
    except (OSError, ValueError, KeyError):
        pass


def abrir(p, conta, visivel):
    PERFIS.mkdir(exist_ok=True)
    ctx = p.chromium.launch_persistent_context(
        str(PERFIS / CONTAS[conta]),
        executable_path=CHROME,
        headless=False,
        viewport={"width": 1200, "height": 850},
        locale="pt-BR",
        args=["--disable-blink-features=AutomationControlled"] + ([] if visivel else ["--window-position=-2400,0"]),
    )
    fechar = ctx.close

    def fechar_e_arrumar(*a, **k):  # vale pra todo script que usa abrir() (bot, agendar.py...)
        try:
            return fechar(*a, **k)
        finally:
            janela_na_tela(conta)
    ctx.close = fechar_e_arrumar
    return ctx


def api(page, caminho):
    return page.evaluate(
        """async ([url, appId]) => {
            const csrf = (document.cookie.match(/csrftoken=([^;]+)/) || [])[1] || '';
            const r = await fetch(url, {headers: {'x-ig-app-id': appId, 'x-csrftoken': csrf,
                       'x-requested-with': 'XMLHttpRequest'}, credentials: 'include'});
            if (!r.ok) return {erro: r.status};
            return await r.json();
        }""",
        ["https://www.instagram.com" + caminho, APP_ID],
    )


def comentarios_teste(page, usuario):
    # A API v1 do site devolve 404; então abre cada reel e lê os comentários
    # das respostas GraphQL que a própria página carrega.
    limite = time.time() - DIAS_MAX * 86400
    achados, vistos = [], set()
    reel_atual = [""]

    def andar(o):
        if isinstance(o, dict):
            u = o.get("user") or o.get("owner")
            if (isinstance(u, dict) and u.get("username") and isinstance(o.get("text"), str)
                    and (o.get("pk") or o.get("id")) and o.get("created_at")):
                yield o
            for v in o.values():
                yield from andar(v)
        elif isinstance(o, list):
            for v in o:
                yield from andar(v)

    def resposta(r):
        if "graphql" not in r.url:
            return
        try:
            dados = r.json()
        except Exception:  # noqa: BLE001
            return
        processar(dados)

    def processar(dados):
        for c in andar(dados):
            cid = str(c.get("pk") or c.get("id"))
            quem = (c.get("user") or c.get("owner"))["username"]
            if cid in vistos or quem == usuario or float(c["created_at"]) < limite:
                continue
            vistos.add(cid)
            if eh_teste(c["text"]):
                achados.append({"id": cid, "usuario": quem, "texto": c["text"],
                                "quando": float(c["created_at"]), "reel": reel_atual[0]})

    page.on("response", resposta)
    try:
        page.goto(f"https://www.instagram.com/{usuario}/reels/", wait_until="domcontentloaded")
        page.wait_for_timeout(random.randint(2500, 3500))
        links = []
        for _ in range(5):  # rola a grade até ter reels suficientes (8 posts/dia x 3 dias)
            links = page.eval_on_selector_all('a[href*="/reel/"],a[href*="/p/"]',
                                              "e => [...new Set(e.map(a => a.getAttribute('href')))]")
            if len(links) >= REELS_OLHADOS:
                break
            page.mouse.wheel(0, 4000)
            page.wait_for_timeout(1500)
        for l in links[:REELS_OLHADOS]:
            reel_atual[0] = "https://www.instagram.com" + l
            page.goto("https://www.instagram.com" + l, wait_until="domcontentloaded")
            page.wait_for_timeout(random.randint(1800, 2800))
            # comentários que já vêm embutidos no HTML da página
            for txt in page.eval_on_selector_all('script[type="application/json"]', "e => e.map(s => s.textContent)"):
                if '"XIGComment"' in txt:
                    try:
                        processar(json.loads(txt))
                    except ValueError:
                        pass
    finally:
        page.remove_listener("response", resposta)
    return achados


def abrir_conversa(page, destino):
    """Abre a conversa com @destino. Tenta o botão do perfil; se não tiver, usa Nova mensagem."""
    page.goto(f"https://www.instagram.com/{destino}/", wait_until="domcontentloaded")
    page.wait_for_timeout(random.randint(3000, 5000))
    botao = page.get_by_role("button", name=re.compile(r"^(Enviar mensagem|Mensagem|Message)$"))
    if botao.count():
        botao.first.click(timeout=15000)
        return
    # sem botão no perfil (ex.: conta privada): Direct > Nova mensagem > busca
    page.goto("https://www.instagram.com/direct/inbox/", wait_until="domcontentloaded")
    page.wait_for_timeout(random.randint(4000, 6000))
    page.get_by_role("button", name=re.compile(r"^(Enviar mensagem|Send message)$")).first.click(timeout=15000)
    page.wait_for_timeout(random.randint(1500, 2500))
    busca = page.locator('div[role="dialog"] input').first
    busca.wait_for(timeout=20000)
    busca.click()
    page.keyboard.type(destino, delay=random.randint(40, 90))
    page.wait_for_timeout(random.randint(3000, 4500))
    page.locator('div[role="dialog"]').get_by_text(destino, exact=True).first.click(timeout=15000)
    page.wait_for_timeout(800)
    page.wait_for_timeout(1000)
    page.locator('div[role="dialog"]').get_by_role("button", name=re.compile(r"^(Conversa|Bate-papo|Conversar|Chat|Avançar|Next)$")).first.click(timeout=15000)


def responder_comentario(page, reel, usuario, texto):
    """Responde no próprio reel o comentário de @usuario (botão Responder do comentário)."""
    page.goto(reel, wait_until="domcontentloaded")
    page.wait_for_timeout(random.randint(5000, 7000))
    ok = page.evaluate("""(u) => {
        const links = [...document.querySelectorAll(`a[href="/${u}/"]`)];
        for (const a of links) {
            let el = a;
            for (let i = 0; i < 8 && el; i++, el = el.parentElement) {
                const b = [...el.querySelectorAll('span,div[role=button],button')]
                    .find(x => /^(Responder|Reply)$/.test((x.textContent || '').trim()));
                if (b) { b.click(); return true; }
            }
        }
        return false;
    }""", usuario)
    if not ok:
        raise RuntimeError("não achei o comentário pra responder")
    page.wait_for_timeout(random.randint(1200, 2000))
    caixa = page.locator('textarea').first
    caixa.wait_for(timeout=15000)
    caixa.click()
    page.keyboard.press("End")
    page.keyboard.type(texto, delay=random.randint(40, 90))
    page.wait_for_timeout(random.randint(800, 1500))
    page.keyboard.press("Enter")
    page.wait_for_timeout(random.randint(3000, 4500))


def mandar_dm(page, destino):
    abrir_conversa(page, destino)
    caixa = page.locator('div[role="textbox"][contenteditable="true"]').first
    caixa.wait_for(timeout=20000)
    page.wait_for_timeout(random.randint(1500, 3000))
    caixa.click()
    for i, linha in enumerate(MENSAGEM):
        if i:
            page.keyboard.press("Shift+Enter")
        page.keyboard.type(linha, delay=random.randint(25, 60))
    page.wait_for_timeout(random.randint(800, 1600))
    page.keyboard.press("Enter")
    page.wait_for_timeout(random.randint(2500, 4000))


def carregar_interacoes():
    try:
        return json.loads(INTERACOES.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"comentarios": {}, "mensagens": {}, "contas": {}}


class trava_arquivo:
    """Trava simples entre processos (leitura em paralelo: cada conta num processo grava o mesmo arquivo)."""
    def __init__(self, arq):
        self.arq = arq.with_suffix(".lock")

    def __enter__(self):
        for _ in range(600):
            try:
                self.fd = os.open(self.arq, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                return self
            except FileExistsError:
                try:  # trava esquecida por processo morto
                    if time.time() - self.arq.stat().st_mtime > 60:
                        self.arq.unlink(missing_ok=True)
                except OSError:
                    pass
                time.sleep(0.05)
        raise TimeoutError("trava de interacoes.json")

    def __exit__(self, *a):
        os.close(self.fd)
        self.arq.unlink(missing_ok=True)


def salvar_interacoes(it):
    with trava_arquivo(INTERACOES):
        _salvar_interacoes(it)


def _salvar_interacoes(it):
    """Grava mesclando com o que está no disco: só as contas desta rodada mudam
    (se duas rodadas se cruzarem, uma não apaga a outra)."""
    minhas = set(it.get("_minhas", []))
    disco = carregar_interacoes()
    for chave in ("comentarios", "mensagens"):
        junto = {k: v for k, v in (disco.get(chave) or {}).items() if v.get("conta") not in minhas}
        junto.update({k: v for k, v in (it.get(chave) or {}).items() if v.get("conta") in minhas})
        it[chave] = junto
    contas = disco.get("contas") or {}
    contas.update({k: v for k, v in (it.get("contas") or {}).items() if k in minhas})
    it["contas"] = contas
    it["atualizado"] = time.time()
    salvar = {k: v for k, v in it.items() if not k.startswith("_")}
    tmp = INTERACOES.with_suffix(".tmp")
    tmp.write_text(json.dumps(salvar, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(INTERACOES)


def registrar_comentarios(it, conta, achados, ja):
    """Guarda todo comentário com "teste" (mesmo os já respondidos) pra aba Interações."""
    reg = it.setdefault("comentarios", {})
    for c in achados:
        r = reg.setdefault(c["id"], {"conta": CONTAS[conta], "visto_em": time.time()})
        r.update({k: c[k] for k in ("usuario", "texto", "quando", "reel") if c.get(k)})
        if not r.get("status"):
            r["status"] = "respondido" if c["usuario"] in ja["usuarios"] else "pendente"
            if r["status"] == "respondido":
                r["obs"] = "já tinha recebido a DM antes"


def marcar_comentario(it, cid, status, obs=""):
    r = it.setdefault("comentarios", {}).get(cid)
    if r is not None:
        r["status"] = status
        r["obs"] = obs
        if status == "respondido":
            r["respondido_em"] = time.time()


def ler_direct(page, usuario):
    """Lê as conversas da DM (caixa principal + pedidos de mensagem) pelo GraphQL que a página carrega.
    Só lista as conversas: não abre nenhuma, então nada fica marcado como visto."""
    threads = {}

    def andar(o):
        if isinstance(o, dict):
            t = o.get("as_ig_direct_thread")
            if isinstance(t, dict) and t.get("users") and t.get("viewer"):
                yield t
            for v in o.values():
                yield from andar(v)
        elif isinstance(o, list):
            for v in o:
                yield from andar(v)

    def processar(dados, pasta):
        for t in andar(dados):
            if t.get("is_group"):
                continue
            msgs = (t.get("slide_messages") or {}).get("edges") or []
            ult = msgs[0]["node"] if msgs else None
            if not ult:
                continue
            u = t["users"][0]
            eu = t["viewer"].get("interop_messaging_user_fbid")
            sf = t.get("system_folder") or t.get("messaging_folder_tag") or ""
            de_mim = ult.get("sender_fbid") == eu
            texto = (ult.get("text_body") or ult.get("igd_snippet") or "").strip()
            if not texto:
                texto = {"MESSAGE_INLINE_SHARE": "[compartilhou algo]"}.get(ult.get("content_type"), "[mídia]")
            atual = threads.get(t["id"])
            if atual and atual["quando"] >= int(ult.get("timestamp_ms") or 0) / 1000:
                continue
            lidos = [int(r.get("watermark_timestamp_ms") or 0) for r in t.get("slide_read_receipts") or []
                     if r.get("participant_fbid") == eu]
            threads[t["id"]] = {
                "conta": usuario, "thread": t["id"], "usuario": u.get("username", ""),
                "nome": u.get("full_name", ""), "foto": u.get("profile_pic_url", ""),
                "pasta": "pedido" if (pasta == "pedido" or sf in ("PENDING", "SPAM")) else "caixa",
                "ultima": texto[:300], "de_mim": de_mim,
                "quando": int(ult.get("timestamp_ms") or 0) / 1000,
                "nao_lida": bool(t.get("marked_as_unread")) or bool(not de_mim and lidos
                                                                    and max(lidos) < int(ult.get("timestamp_ms") or 0)),
            }

    pasta_atual = ["caixa"]

    def resposta(r):
        if "graphql" not in r.url:
            return
        try:
            processar(r.json(), pasta_atual[0])
        except Exception:  # noqa: BLE001
            pass

    page.on("response", resposta)
    try:
        for pasta, url in (("caixa", "/direct/inbox/"), ("pedido", "/direct/requests/")):
            pasta_atual[0] = pasta
            page.goto("https://www.instagram.com" + url, wait_until="domcontentloaded")
            page.wait_for_timeout(random.randint(4000, 5000))
            for txt in page.eval_on_selector_all('script[type="application/json"]', "e => e.map(s => s.textContent)"):
                if "as_ig_direct_thread" in txt:
                    try:
                        processar(json.loads(txt), pasta)
                    except ValueError:
                        pass
            for _ in range(2):  # rola a lista pra carregar mais conversas
                page.mouse.move(300, 500)
                page.mouse.wheel(0, 3000)
                page.wait_for_timeout(random.randint(1200, 1800))
    finally:
        page.remove_listener("response", resposta)
    return list(threads.values())


def logado(page):
    page.goto("https://www.instagram.com/", wait_until="domcontentloaded")
    page.wait_for_timeout(3000)
    return "sessionid" in {c["name"] for c in page.context.cookies("https://www.instagram.com")}


def rodar_conta(p, conta, seco, estado, it, so_ler=False):
    usuario = CONTAS[conta]
    if not (PERFIS / CONTAS[conta]).exists():
        log(f"{conta}: sem login ainda (rode --login {conta})")
        return
    it.setdefault("_minhas", []).append(usuario)
    ctx = abrir(p, conta, visivel=False)
    try:
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        if not logado(page):
            log(f"{conta}: deslogado, precisa --login {conta}")
            it.setdefault("contas", {})[usuario] = {"ok": False, "em": time.time(), "erro": "deslogada"}
            return
        it.setdefault("contas", {})[usuario] = {"ok": True, "em": time.time()}
        ja = estado.setdefault(conta, {"comentarios": [], "usuarios": []})
        achados = comentarios_teste(page, usuario)
        registrar_comentarios(it, conta, achados, ja)
        salvar_interacoes(it)
        novos = [c for c in achados
                 if c["id"] not in ja["comentarios"] and c["usuario"] not in ja["usuarios"]]
        if so_ler or not ENVIAR:
            novos = []
        log(f"{conta}: {len(novos)} comentário(s) novo(s) com teste")
        if PROGRESSO_ATIVO:
            d = json.loads(PROGRESSO.read_text(encoding="utf-8"))
            progresso(conta=usuario, dms_total=d.get("dms_total", 0) + min(len(novos), MAX_DMS_POR_RODADA))
        enviados = 0
        for c in novos:
            if enviados >= MAX_DMS_POR_RODADA:
                log(f"{conta}: limite da rodada, resto fica pra próxima")
                break
            if seco:
                log(f"  [seco] mandaria pra @{c['usuario']}: {c['texto']!r}")
                continue
            try:
                mandar_dm(page, c["usuario"])
                log(f"  DM enviada pra @{c['usuario']}")
                marcar_comentario(it, c["id"], "respondido", "DM automática enviada")
                if c.get("reel"):
                    try:
                        responder_comentario(page, c["reel"], c["usuario"], RESPOSTA_COMENTARIO)
                        log(f"  respondi o comentário de @{c['usuario']}")
                        it["comentarios"][c["id"]]["obs"] = "DM enviada e comentário respondido"
                    except Exception as e:  # noqa: BLE001
                        log(f"  não respondi o comentário de @{c['usuario']}: {str(e).splitlines()[0]}")
                ja["usuarios"].append(c["usuario"])
                enviados += 1
                if PROGRESSO_ATIVO:
                    d = json.loads(PROGRESSO.read_text(encoding="utf-8"))
                    progresso(dms_feitas=d.get("dms_feitas", 0) + 1)
            except Exception as e:  # noqa: BLE001
                log(f"  falhou @{c['usuario']}: {str(e).splitlines()[0]}")
                falhas = ja.setdefault("falhas", {})
                falhas[c["id"]] = falhas.get(c["id"], 0) + 1
                if falhas[c["id"]] < 3:  # tenta de novo nas próximas rodadas
                    marcar_comentario(it, c["id"], "pendente", f"DM falhou {falhas[c['id']]}x, tenta de novo")
                    salvar_estado(estado)
                    salvar_interacoes(it)
                    continue
                marcar_comentario(it, c["id"], "falhou", "DM não foi (3 tentativas)")
            ja["comentarios"].append(c["id"])
            salvar_estado(estado)
            salvar_interacoes(it)
            if enviados and c is not novos[-1]:
                time.sleep(random.uniform(*PAUSA_DM))
        try:
            conversas = ler_direct(page, usuario)
            msgs = it.setdefault("mensagens", {})
            # chave = conta:thread (conversa entre duas contas nossas tem o mesmo id nas duas)
            atuais = {f"{usuario}:{c['thread']}" for c in conversas}
            for k in [k for k, v in msgs.items() if v.get("conta") == usuario]:
                if k not in atuais and conversas:
                    msgs[k]["sumiu"] = True
            for c in conversas:
                msgs[f"{usuario}:{c['thread']}"] = c
            log(f"{conta}: {len(conversas)} conversa(s) na DM")
        except Exception as e:  # noqa: BLE001
            log(f"{conta}: erro lendo DM: {str(e).splitlines()[0]}")
            it["contas"][usuario] = {"ok": False, "em": time.time(), "erro": "não consegui ler a DM"}
        salvar_interacoes(it)
    finally:
        ctx.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--login", choices=CONTAS)
    ap.add_argument("--conta", choices=CONTAS)
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--ler", action="store_true", help="só atualiza comentários e DMs pro app, não manda nada")
    ap.add_argument("--rapido", action="store_true", help="botão do app: manda DM em todas as contas agora, pausas curtas")
    a = ap.parse_args()
    global ENVIAR, MAX_DMS_POR_RODADA, PAUSA_DM, PROGRESSO_ATIVO
    if a.rapido:
        ENVIAR, MAX_DMS_POR_RODADA, PAUSA_DM, PROGRESSO_ATIVO = not a.ler, 999, (10, 20), True
    with sync_playwright() as p:
        if a.login:
            ctx = abrir(p, a.login, visivel=True)
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            page.goto("https://www.instagram.com/accounts/login/")
            print(f"Faça login como @{CONTAS[a.login]} na janela. Ela fecha sozinha quando detectar o login.")
            for _ in range(1200):
                try:
                    if "sessionid" in {c["name"] for c in ctx.cookies("https://www.instagram.com")}:
                        time.sleep(5)
                        print("Login detectado, pronto.")
                        break
                except Exception:  # noqa: BLE001
                    print("Janela fechada antes do login.")
                    return
                time.sleep(1)
            try:
                ctx.close()
            except Exception:  # noqa: BLE001
                pass
            return
        if a.ler and not a.conta:
            return ler_em_paralelo(list(CONTAS))
        estado = carregar_estado()
        it = carregar_interacoes()
        lista = [a.conta] if a.conta else list(CONTAS)
        if PROGRESSO_ATIVO:
            PROGRESSO.unlink(missing_ok=True)
            progresso(inicio=time.time(), contas_total=len(lista), contas_feitas=0, dms_total=0, dms_feitas=0,
                      pid=os.getpid(), conta="", acabou=0)
        for conta in lista:
            try:
                rodar_conta(p, conta, a.seco, estado, it, so_ler=a.ler)
            except Exception as e:  # noqa: BLE001
                log(f"{conta}: erro {str(e).splitlines()[0]}")
                it.setdefault("_minhas", []).append(CONTAS[conta])
                it.setdefault("contas", {})[CONTAS[conta]] = {"ok": False, "em": time.time(),
                                                              "erro": str(e).splitlines()[0][:120]}
            if PROGRESSO_ATIVO:
                d = json.loads(PROGRESSO.read_text(encoding="utf-8"))
                progresso(contas_feitas=d.get("contas_feitas", 0) + 1)
        if not a.ler:  # leitura em paralelo: vários processos, nenhum mexe no estado das DMs
            salvar_estado(estado)
        salvar_interacoes(it)
        if PROGRESSO_ATIVO:
            progresso(acabou=time.time(), conta="")


def ler_em_paralelo(lista):
    """Só leitura: cada conta num processo próprio (bot_dm.py --ler --conta X), PARALELO de cada vez.
    50 contas ficam em ~7-9 min em vez de ~1 min e meio cada uma em fila."""
    import subprocess
    if PROGRESSO_ATIVO:
        PROGRESSO.unlink(missing_ok=True)
        progresso(inicio=time.time(), contas_total=len(lista), contas_feitas=0, dms_total=0, dms_feitas=0,
                  pid=os.getpid(), conta="", acabou=0, paralelo=min(PARALELO, len(lista)))
    fila, rodando, feitas = list(lista), {}, 0
    flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    while fila or rodando:
        while fila and len(rodando) < PARALELO:
            c = fila.pop(0)
            rodando[c] = (subprocess.Popen([sys.executable, __file__, "--ler", "--conta", c], cwd=str(BASE),
                                           creationflags=flags, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL),
                          time.time())
            time.sleep(random.uniform(1, 3))  # não abre todos os Chrome no mesmo segundo
        for c, (pr, t0) in list(rodando.items()):
            if pr.poll() is None and time.time() - t0 > 300:  # conta travada: desiste dela
                pr.kill()
                log(f"{c}: passou de 5 min, parei")
            if pr.poll() is not None:
                del rodando[c]
                feitas += 1
                if PROGRESSO_ATIVO:
                    progresso(contas_feitas=feitas, conta=", ".join(CONTAS[x] for x in rodando))
        if PROGRESSO_ATIVO and rodando:
            progresso(conta=", ".join(CONTAS[x] for x in rodando))
        time.sleep(1)
    if PROGRESSO_ATIVO:
        progresso(acabou=time.time(), conta="")


if __name__ == "__main__":
    sys.exit(main())
