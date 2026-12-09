"""Troca nome e @ de uma conta pelo Accounts Center. Uso: python perfil_ig.py pasta "Nome" usuario saida.png"""
import os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
pasta, nome, user, out = sys.argv[1:5]
DIR = Path(os.environ["LOCALAPPDATA"])/"FIDEStu"/"contas"/pasta
def campo(pg, rotulo, valor):
    pg.goto("https://accountscenter.instagram.com/profiles/"); pg.wait_for_timeout(7000)
    pg.locator("a[href*='/profiles/'], [role=link]").filter(has_text=re.compile("Instagram")).first.click(); pg.wait_for_timeout(5000)
    pg.get_by_text(re.compile(f"^{rotulo}$")).first.click(); pg.wait_for_timeout(4000)
    inp = pg.locator("[role=dialog] input[type=text], [role=dialog] input:not([type])").first
    inp.fill(""); inp.type(valor, delay=40); pg.wait_for_timeout(3500)
    print(rotulo, "->", pg.locator("[role=dialog]").last.inner_text()[:250].replace("\n"," | "))
    pg.get_by_role("button", name=re.compile("^(Concluir|Done|Salvar|Save)$")).last.click(); pg.wait_for_timeout(6000)
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(str(DIR), executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=False, locale="pt-BR", args=["--disable-blink-features=AutomationControlled","--window-position=-2400,0"])
    pg = ctx.pages[0]
    try:
        campo(pg, "Nome", nome)
        campo(pg, "Nome de usuário", user)
    except Exception as e:
        print("ERRO", str(e).splitlines()[0])
    pg.screenshot(path=out)
    pg.goto("https://www.instagram.com/accounts/edit/"); pg.wait_for_timeout(6000)
    print("agora:", pg.locator("main").inner_text()[:120].replace("\n"," | "))
    ctx.close()
