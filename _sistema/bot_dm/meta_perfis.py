import os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
DIR = Path(os.environ["LOCALAPPDATA"])/"FIDEStu"/"contas"/sys.argv[1]
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(str(DIR), executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=False, locale="pt-BR", args=["--disable-blink-features=AutomationControlled","--window-position=-2400,0"])
    pg = ctx.pages[0]
    pg.goto("https://accountscenter.instagram.com/profiles/"); pg.wait_for_timeout(9000)
    pg.get_by_text("Gerenciar conta").first.click(); pg.wait_for_timeout(7000)
    print(pg.locator("body").inner_text()[:1200])
    ctx.close()
