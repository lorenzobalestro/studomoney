"""Troca nome e @ pelo Accounts Center. Uso: python perfil_meta.py pasta user_atual "Nome" novo_user"""
import os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
pasta, user, nome, novo = sys.argv[1:5]
DIR = Path(os.environ["LOCALAPPDATA"])/"FIDEStu"/"contas"/pasta
def dlg(pg): return pg.locator("[role=dialog]").last.inner_text()[:300].replace("\n"," | ")
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(str(DIR), executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=False, locale="pt-BR", args=["--disable-blink-features=AutomationControlled","--window-position=-2400,0"])
    pg = ctx.pages[0]
    def abrir():
        pg.goto("https://accountscenter.instagram.com/profiles/"); pg.wait_for_timeout(8000)
        pg.get_by_text(re.compile(r"^\d+ perfis$")).first.click(); pg.wait_for_timeout(5000)
        pg.get_by_text(user, exact=True).first.click(); pg.wait_for_timeout(5000)
    for campo, valor in ([("Nome", nome)] if nome != "-" else []) + [("Nome de usuário", novo)]:
        try:
            abrir()
            pg.locator("[role=dialog]").last.get_by_text(campo, exact=True).click(); pg.wait_for_timeout(4000)
            inp = pg.locator("[role=dialog] input").last
            inp.fill(""); inp.type(valor, delay=60); pg.wait_for_timeout(4000)
            pg.locator("[role=dialog]").last.get_by_role("button", name=re.compile("^Concluir|^Concluído|^Salvar")).last.click(); pg.wait_for_timeout(7000)
            print(campo, "->", dlg(pg))
            if campo == "Nome de usuário": user = novo
        except Exception as e:
            print(campo, "ERRO", str(e).splitlines()[0], "|", dlg(pg) if pg.locator("[role=dialog]").count() else "")
    pg.screenshot(path=os.path.join(__import__("tempfile").gettempdir(), "pf.png")); ctx.close()
