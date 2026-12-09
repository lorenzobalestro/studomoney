"""Preenche o cadastro do Hotmail (e-mail, nome, nascimento) e deixa senha/captcha/código pro usuário.
Uso: python criar_hotmail.py pasta Nome Sobrenome usuario dia mes ano
"""
import os
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

pasta, nome, sobrenome, usuario, dia, mes, ano = sys.argv[1:8]
DIR = Path(os.environ["LOCALAPPDATA"]) / "FIDEStu" / "contas" / pasta
feito = set()


def tenta(pg, chave, fn):
    if chave in feito:
        return
    try:
        if fn():
            feito.add(chave)
            pg.wait_for_timeout(800)
            botao = pg.get_by_role("button", name="Avançar").or_(pg.get_by_role("button", name="Next")).or_(
                pg.locator('[data-testid="primaryButton"]')).or_(pg.locator("#iSignupAction"))
            if botao.count():
                botao.first.click()
            pg.wait_for_timeout(3000)
    except Exception:  # noqa: BLE001
        pass


def email(pg):
    el = pg.locator('input[type="email"], input[name="MemberName"], #usernameInput')
    if not el.count() or not el.first.is_visible():
        return False
    el.first.fill(f"{usuario}@hotmail.com")
    return True


def nomes(pg):
    a = pg.locator('#firstNameInput, input[name="FirstName"], #FirstName')
    b = pg.locator('#lastNameInput, input[name="LastName"], #LastName')
    if not a.count() or not a.first.is_visible():
        return False
    a.first.fill(nome)
    b.first.fill(sobrenome)
    return True


def nasc(pg):
    d = pg.locator('#BirthDay, select[name="BirthDay"], [name="BirthDay"], #BirthDayDropdown')
    if not d.count() or not d.first.is_visible():
        return False
    pais = pg.locator('#countryDropdownId, #Country, select[name="Country"]')
    m = pg.locator('#BirthMonth, select[name="BirthMonth"], [name="BirthMonth"], #BirthMonthDropdown')
    y = pg.locator('#BirthYear, input[name="BirthYear"], [name="BirthYear"]')
    for el, v in ((d, dia), (m, mes)):
        if el.first.evaluate("e => e.tagName") == "SELECT":
            el.first.select_option(value=v)
        else:
            el.first.click()
            pg.wait_for_timeout(600)
            opts = pg.get_by_role("option")
            opts.nth(int(v) - 1).click()
            pg.wait_for_timeout(400)
    y.first.fill(ano)
    _ = pais
    return True


with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(
        str(DIR), executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=False, locale="pt-BR", no_viewport=True,
        args=["--disable-blink-features=AutomationControlled"])
    pg = ctx.pages[0] if ctx.pages else ctx.new_page()
    pg.goto("https://signup.live.com/signup?lic=1")
    pg.wait_for_timeout(5000)
    fim = time.time() + 1800
    while time.time() < fim and ctx.pages and not all(x.is_closed() for x in ctx.pages):
        tenta(pg, "email", lambda: email(pg))
        tenta(pg, "nome", lambda: nomes(pg))
        tenta(pg, "nasc", lambda: nasc(pg))
        if len(feito) == 3:
            print(f"{pasta}: {usuario}@hotmail.com preenchido; falta senha/captcha.", flush=True)
            feito.add("ok")
        time.sleep(2)
    while ctx.pages and not all(x.is_closed() for x in ctx.pages):
        time.sleep(2)
