"""Desliga a 'Resposta automática' (1ª DM) do Business Suite numa conta do FIDE.
Uso: python desligar_auto.py CONTA_CURTA
"""
import re
import sys

from playwright.sync_api import sync_playwright

import bot_dm

URL = "https://business.facebook.com/latest/inbox/automated_responses"


def fechar_camadas(pg):
    for _ in range(3):
        f = pg.get_by_role("button", name=re.compile("^(Fechar|Close)$"))
        if f.count():
            f.first.click(force=True)
            pg.wait_for_timeout(1000)
        pg.keyboard.press("Escape")


def carregar(pg):
    pg.goto(URL)
    pg.get_by_text(re.compile("^(Criar automação|Create automation)$")).first.wait_for(timeout=60000)
    pg.wait_for_timeout(5000)
    fechar_camadas(pg)
    try:  # tabela das automações (se existir) aparece depois
        pg.locator("[role=switch]").first.wait_for(timeout=15000)
    except Exception:  # noqa: BLE001
        pass


def estado(pg):
    s = pg.locator("[role=switch]")
    return [s.nth(i).get_attribute("aria-checked") for i in range(s.count())]


def main(conta):
    with sync_playwright() as p:
        ctx = bot_dm.abrir(p, conta, False)
        pg = ctx.pages[0]
        try:
            carregar(pg)
            print(conta, "antes:", estado(pg))
            # liga/desliga direto na lista
            s = pg.locator("[role=switch]")
            for i in range(s.count()):
                if s.nth(i).get_attribute("aria-checked") == "true":
                    s.nth(i).click(force=True)
                    pg.wait_for_timeout(3000)
                    conf = pg.get_by_role("button", name=re.compile("^(Desativar|Desligar|Turn off|Confirmar|Confirm)$"))
                    if conf.count():
                        conf.first.click(force=True)
                        pg.wait_for_timeout(3000)
            # se não havia switch na lista, entra na automação e desliga lá dentro
            if not s.count():
                ed = pg.get_by_role("link", name=re.compile("^(Editar|Edit)$"))
                if ed.count():
                    ed.first.click(force=True)
                    pg.wait_for_timeout(6000)
                    sw = pg.locator("[role=switch]").first
                    if sw.count() and sw.get_attribute("aria-checked") == "true":
                        sw.click()
                        pg.wait_for_timeout(1500)
                        pg.get_by_role("button", name=re.compile("^(Salvar alterações|Save changes)$")).first.click()
                        pg.wait_for_timeout(8000)
                    print(conta, "dentro da automação:", sw.get_attribute("aria-checked") if sw.count() else None)
            carregar(pg)
            print(conta, "depois:", estado(pg))
            pg.screenshot(path=f"auto_{conta}.png")
        finally:
            ctx.close()


if __name__ == "__main__":
    main(sys.argv[1])
