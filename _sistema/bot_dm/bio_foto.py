"""Foto + bio no IG web. Uso: python bio_foto.py pasta "bio" [foto.jpg]  (bio '?' = só lê a bio atual)"""
import os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
pasta, bio = sys.argv[1:3]; foto = sys.argv[3] if len(sys.argv) > 3 else None
DIR = Path(os.environ["LOCALAPPDATA"])/"FIDEStu"/"contas"/pasta
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(str(DIR), executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=False, locale="pt-BR", args=["--disable-blink-features=AutomationControlled","--window-position=-2400,0"])
    pg = ctx.pages[0]
    try:
        if bio == "?":
            pg.goto(f"https://www.instagram.com/accounts/edit/"); pg.wait_for_timeout(8000)
            print(pg.locator("textarea").first.input_value())
        else:
            pg.goto("https://www.instagram.com/accounts/edit/"); pg.wait_for_timeout(8000)
            if foto:
                pg.locator("input[type=file]").first.set_input_files(foto); pg.wait_for_timeout(10000)
                print("foto ok")
            t = pg.locator("textarea").first; t.fill(bio); pg.wait_for_timeout(1500)
            pg.get_by_role("button", name="Enviar").click(); pg.wait_for_timeout(6000)
            print("ok", pg.locator("textarea").first.input_value())
    except Exception as e:
        print("ERRO", str(e).splitlines()[0])
    pg.screenshot(path=os.path.join(__import__("tempfile").gettempdir(), "bf.png")); ctx.close()
