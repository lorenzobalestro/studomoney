"""Bot comentário -> DM (grátis, roda no PC).

Quem comenta "teste" (qualquer jeito: TESTE, Teste!, teste...) nos reels
recentes de cada conta recebe uma DM com o texto aprovado.

Cada conta usa um perfil de navegador SEPARADO (pasta perfis/<conta>),
então as contas nunca se misturam.

Uso:
  python bot_dm.py --login julia     abre o Chrome dessa conta pra você logar (uma vez)
  python bot_dm.py                   roda uma rodada em todas as contas logadas
  python bot_dm.py --conta julia     roda só uma conta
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
LOG = BASE / "bot_dm.log"
CHROME = next((str(c) for c in [Path(os.environ.get("ProgramFiles", "")) / "Google/Chrome/Application/chrome.exe",
                                 Path(os.environ.get("ProgramFiles(x86)", "")) / "Google/Chrome/Application/chrome.exe",
                                 Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe"] if c.exists()),
              r"C:\Program Files\Google\Chrome\Application\chrome.exe")
APP_ID = "936619743392459"

CONTAS = {
    "julia": "juliavallentes",
    "cecilia": "ceciliatestes",
    "rafa": "rafalimatestes",
    "isa": "isarochatestes",
}

# Linhas da DM (cada item vira uma linha).
MENSAGEM = [
    "Oii amg, vi teu comentário 👀",
    "Se você tá com aquela dúvida que não sai da cabeça, eu te ajudo a descobrir a verdade, sem confronto e sem exposição.",
    "Entra no meu site: provaoculta.com",
    "Clica em \"Solicitar teste\", preenche o formulário do seu parceiro(a) e já já começamos 🔥",
]

REELS_OLHADOS = 15          # últimos posts/reels de cada conta
DIAS_MAX = 3                # só comentários dos últimos N dias
MAX_DMS_POR_RODADA = 8      # por conta, pra não chamar atenção
PAUSA_DM = (35, 90)         # segundos entre uma DM e outra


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


def abrir(p, conta, visivel):
    PERFIS.mkdir(exist_ok=True)
    return p.chromium.launch_persistent_context(
        str(PERFIS / CONTAS[conta]),
        executable_path=CHROME,
        headless=False,
        viewport={"width": 1200, "height": 850},
        locale="pt-BR",
        args=["--disable-blink-features=AutomationControlled"] + ([] if visivel else ["--window-position=-2400,0"]),
    )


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
                achados.append({"id": cid, "usuario": quem, "texto": c["text"]})

    page.on("response", resposta)
    try:
        page.goto(f"https://www.instagram.com/{usuario}/reels/", wait_until="domcontentloaded")
        page.wait_for_timeout(random.randint(4000, 6000))
        links = page.eval_on_selector_all('a[href*="/reel/"],a[href*="/p/"]',
                                          "e => [...new Set(e.map(a => a.getAttribute('href')))]")
        for l in links[:REELS_OLHADOS]:
            page.goto("https://www.instagram.com" + l, wait_until="domcontentloaded")
            page.wait_for_timeout(random.randint(3500, 6000))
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


def logado(page):
    page.goto("https://www.instagram.com/", wait_until="domcontentloaded")
    page.wait_for_timeout(3000)
    return "sessionid" in {c["name"] for c in page.context.cookies("https://www.instagram.com")}


def rodar_conta(p, conta, seco, estado):
    usuario = CONTAS[conta]
    if not (PERFIS / CONTAS[conta]).exists():
        log(f"{conta}: sem login ainda (rode --login {conta})")
        return
    ctx = abrir(p, conta, visivel=False)
    try:
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        if not logado(page):
            log(f"{conta}: deslogado, precisa --login {conta}")
            return
        ja = estado.setdefault(conta, {"comentarios": [], "usuarios": []})
        novos = [c for c in comentarios_teste(page, usuario)
                 if c["id"] not in ja["comentarios"] and c["usuario"] not in ja["usuarios"]]
        log(f"{conta}: {len(novos)} comentário(s) novo(s) com teste")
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
                ja["usuarios"].append(c["usuario"])
                enviados += 1
            except Exception as e:  # noqa: BLE001
                log(f"  falhou @{c['usuario']}: {str(e).splitlines()[0]}")
                falhas = ja.setdefault("falhas", {})
                falhas[c["id"]] = falhas.get(c["id"], 0) + 1
                if falhas[c["id"]] < 3:  # tenta de novo nas próximas rodadas
                    salvar_estado(estado)
                    continue
            ja["comentarios"].append(c["id"])
            salvar_estado(estado)
            if enviados and c is not novos[-1]:
                time.sleep(random.uniform(*PAUSA_DM))
    finally:
        ctx.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--login", choices=CONTAS)
    ap.add_argument("--conta", choices=CONTAS)
    ap.add_argument("--seco", action="store_true")
    a = ap.parse_args()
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
        estado = carregar_estado()
        for conta in ([a.conta] if a.conta else list(CONTAS)):
            try:
                rodar_conta(p, conta, a.seco, estado)
            except Exception as e:  # noqa: BLE001
                log(f"{conta}: erro {e}")
        salvar_estado(estado)


if __name__ == "__main__":
    sys.exit(main())
