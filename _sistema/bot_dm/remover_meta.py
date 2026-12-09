"""Tira um Instagram da Conta Meta. Uso: python remover_meta.py pasta usuario [confirmar]"""
import os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
pasta, user = sys.argv[1:3]; ir = len(sys.argv) > 3
DIR = Path(os.environ["LOCALAPPDATA"])/"FIDEStu"/"contas"/pasta
def txt(pg): return pg.locator("[role=dialog]").last.inner_text()[:600].replace("\n"," | ") if pg.locator("[role=dialog]").count() else pg.locator("body").inner_text()[-500:].replace("\n"," | ")
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(str(DIR), executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=False, locale="pt-BR", args=["--disable-blink-features=AutomationControlled","--window-position=-2400,0"])
    pg = ctx.pages[0]
    try:
        pg.goto("https://accountscenter.instagram.com/profiles/"); pg.wait_for_timeout(8000)
        pg.get_by_text("Gerenciar conta").first.click(); pg.wait_for_timeout(7000)
        nome = pg.get_by_text(user, exact=True).first
        box = nome.locator("xpath=ancestor::*[.//*[normalize-space(text())='Gerenciar']][1]")
        box.get_by_text("Gerenciar", exact=True).first.click(); pg.wait_for_timeout(6000)
        print("1:", txt(pg))
        if ir:
            pg.get_by_text("Migrar para uma nova Conta Meta").first.click(); pg.wait_for_timeout(5000)
            print("2:", txt(pg))
            for _ in range(4):
                b = pg.locator("[role=dialog] [role=button], [role=dialog] button").filter(has_text=re.compile("^(Continuar|Avançar|Migrar.*|Remover.*|Sim.*|Confirmar)$"))
                if not b.count(): break
                b.last.click(); pg.wait_for_timeout(6000)
                print("+:", txt(pg))
    except Exception as e:
        print("ERRO", str(e).splitlines()[0])
    pg.screenshot(path=os.path.join(__import__("tempfile").gettempdir(), "rm.png")); ctx.close()
