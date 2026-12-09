"""Tira todos os seguidores e deixa de seguir todos, devagar. Uso: python limpar_conta.py pasta usuario"""
import os, random, re, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
pasta, user = sys.argv[1:3]
DIR = Path(os.environ["LOCALAPPDATA"])/"FIDEStu"/"contas"/pasta
LOG = Path(__file__).with_name(f"limpar_{pasta}.log")
def log(m):
    print(m, flush=True); LOG.open("a", encoding="utf-8").write(time.strftime("%H:%M:%S ")+m+"\n")

def rodada(pg, aba, botao, confirma):
    pg.goto(f"https://www.instagram.com/{user}/"); pg.wait_for_timeout(6000)
    pg.get_by_text(re.compile("seguidores" if aba == "followers" else "seguindo")).first.click(); pg.wait_for_timeout(6000)
    feitos = 0
    while True:
        dlg = pg.locator("[role=dialog]").last
        b = dlg.locator("button, [role=button]").filter(has_text=botao)
        if not b.count():
            dlg.locator("div[style*='overflow']").last.evaluate("e=>e.scrollTop=e.scrollHeight") if dlg.locator("div[style*='overflow']").count() else None
            pg.wait_for_timeout(3000)
            if not dlg.locator("button, [role=button]").filter(has_text=botao).count():
                return feitos
            continue
        b.first.click(); pg.wait_for_timeout(1500)
        c = pg.locator("[role=dialog] button, [role=dialog] [role=button]").filter(has_text=confirma)
        if c.count(): c.last.click()
        feitos += 1
        log(f"{aba}: {feitos}")
        pg.wait_for_timeout(random.randint(5000, 9000))
        if feitos % 20 == 0:
            pg.wait_for_timeout(random.randint(60000, 90000))

with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(str(DIR), executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=False, locale="pt-BR", args=["--disable-blink-features=AutomationControlled","--window-position=-2400,0"])
    pg = ctx.pages[0]
    try:
        for _ in range(3):
            n = rodada(pg, "followers", re.compile("^Remover$"), re.compile("^Remover$"))
            log(f"seguidores removidos nesta passada: {n}")
            if not n: break
        for _ in range(3):
            n = rodada(pg, "following", re.compile("^Seguindo$"), re.compile("^Deixar de seguir$"))
            log(f"deixou de seguir nesta passada: {n}")
            if not n: break
        pg.goto(f"https://www.instagram.com/{user}/"); pg.wait_for_timeout(6000)
        log("FIM " + pg.locator("header").inner_text().replace("\n"," | ")[:200])
    except Exception as e:
        log("ERRO " + str(e).splitlines()[0]); pg.screenshot(path=str(LOG.with_suffix(".png")))
    ctx.close()
