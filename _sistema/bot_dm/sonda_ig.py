import os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
pasta, user, out = sys.argv[1:4]
DIR = Path(os.environ["LOCALAPPDATA"])/"FIDEStu"/"contas"/pasta
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(str(DIR), executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=False, locale="pt-BR", args=["--disable-blink-features=AutomationControlled","--window-position=-2400,0"])
    pg = ctx.pages[0]
    if user == "?":
        pg.goto("https://www.instagram.com/accounts/edit/"); pg.wait_for_timeout(7000)
        print(pg.url); pg.screenshot(path=out); ctx.close(); sys.exit()
    pg.goto(f"https://www.instagram.com/{user}/"); pg.wait_for_timeout(6000)
    pg.get_by_text(__import__('re').compile('seguidores')).first.click(); pg.wait_for_timeout(6000)
    print(pg.url, pg.locator("[role=dialog]").count())
    print([b.inner_text() for b in pg.locator("[role=dialog] button, [role=dialog] [role=button]").all()][:15])
    pg.screenshot(path=out)
    ctx.close()
