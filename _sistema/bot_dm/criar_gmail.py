"""Preenche o cadastro do Gmail até a tela de senha e deixa a janela aberta pro usuário terminar.
Uso: python criar_gmail.py nova1 Lívia Castro liviainvestiga.testes 14 3 2001
"""
import os
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

pasta, nome, sobrenome, usuario, dia, mes, ano = sys.argv[1:8]
DIR = Path(os.environ["LOCALAPPDATA"]) / "FIDEStu" / "contas" / pasta


def passo(pg, ms=2500):
    pg.wait_for_timeout(ms)


def escolher(pg, seletor, texto):
    el = pg.locator(seletor)
    if el.evaluate("e => e.tagName") == "SELECT":
        el.select_option(label=texto)
        return
    el.click()
    passo(pg, 800)
    pg.get_by_role("option", name=texto, exact=True).first.click()
    passo(pg, 600)


def avancar(pg):
    pg.get_by_role("button", name="Avançar").or_(pg.get_by_role("button", name="Next")).first.click()
    passo(pg, 3500)


with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(
        str(DIR), executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=False, locale="pt-BR", no_viewport=True,
        args=["--disable-blink-features=AutomationControlled"])
    pg = ctx.pages[0] if ctx.pages else ctx.new_page()
    try:
        pg.goto("https://accounts.google.com/signup")
        passo(pg, 4000)
        pg.locator('input[name="firstName"]').fill(nome)
        pg.locator('input[name="lastName"]').fill(sobrenome)
        avancar(pg)
        pg.locator('input[name="day"]').fill(dia)
        MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto",
                 "Setembro", "Outubro", "Novembro", "Dezembro"]
        escolher(pg, "#month", MESES[int(mes) - 1])
        pg.locator('input[name="year"]').fill(ano)
        escolher(pg, "#gender", "Feminino")
        avancar(pg)
        # tela de escolher endereço: opção "criar o seu próprio"
        proprio = pg.get_by_text("Criar seu próprio endereço do Gmail").or_(pg.get_by_text("Crie seu próprio endereço do Gmail"))
        if proprio.count():
            proprio.first.click()
            passo(pg, 1000)
        pg.locator('input[name="Username"]').fill(usuario)
        avancar(pg)
        print(f"{pasta}: pronto até a senha ({usuario}@gmail.com). Termine na janela.", flush=True)
    except Exception as e:  # noqa: BLE001
        print(f"{pasta}: parei em {pg.url[:90]} ({str(e).splitlines()[0]}). Termine na janela.", flush=True)
    # fica aberto até o usuário fechar a janela
    while ctx.pages and not all(x.is_closed() for x in ctx.pages):
        time.sleep(2)
