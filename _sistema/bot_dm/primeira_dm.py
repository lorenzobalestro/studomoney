"""Liga a 'Resposta automática' (1ª DM) do Business Suite numa conta do FIDE.
Uso: python primeira_dm.py CONTA_CURTA
"""
import re
import sys

from playwright.sync_api import sync_playwright

import bot_dm

TEXTO = [
    "Oii amg, tudo bem? 😊 já viu meu site na bio?",
]


# NUNCA mandar link pela DM (o link fica só na bio).
assert not any(re.search(r"https?://|\.com|www\.", l) for l in TEXTO), "link na DM é proibido"


def main(conta):
    with sync_playwright() as p:
        ctx = bot_dm.abrir(p, conta, False)
        pg = ctx.pages[0]
        try:
            pg.goto("https://business.facebook.com/latest/inbox/automated_responses")
            pg.wait_for_timeout(8000)
            if "loginpage" in pg.url:
                pg.locator("[role=button],button,a").filter(has_text="Continuar com o Instagram").first.click(force=True)
                pg.wait_for_timeout(12000)
                pg.goto("https://business.facebook.com/latest/inbox/automated_responses")
                pg.wait_for_timeout(9000)
            pg.get_by_text(re.compile("^(Criar automação|Create automation)$")).first.wait_for(timeout=60000)
            pg.wait_for_timeout(3000)
            for _ in range(3):  # fecha camada invisível de boas-vindas
                f = pg.get_by_role("button", name=re.compile("^(Fechar|Close)$"))
                if f.count():
                    f.first.click(force=True)
                    pg.wait_for_timeout(1500)
                pg.keyboard.press("Escape")
            for _ in range(3):  # fecha camada invisível de boas-vindas
                f = pg.get_by_role("button", name=re.compile("^(Fechar|Close)$"))
                if f.count():
                    f.first.click(force=True)
                    pg.wait_for_timeout(1000)
                pg.keyboard.press("Escape")
            if pg.locator("[role=switch]").count():  # já existe: edita o texto
                pg.get_by_role("link", name=re.compile("^(Editar|Edit)$")).first.click(force=True)
            else:
                pg.get_by_text(re.compile("^(Criar automação|Create automation)$")).first.click()
                pg.wait_for_timeout(3000)
                pg.get_by_role("button", name=re.compile("^(Resposta automática|Auto reply)")).first.click()
            pg.wait_for_timeout(6000)
            caixa = pg.locator("textarea, [role=textbox]").first
            caixa.click()
            pg.keyboard.press("Control+A")
            pg.keyboard.press("Delete")
            for i, linha in enumerate(TEXTO):
                if i:
                    pg.keyboard.press("Shift+Enter")
                pg.keyboard.type(linha, delay=15)
            sw = pg.locator("[role=switch]").first
            if sw.get_attribute("aria-checked") != "true":
                sw.click()
                pg.wait_for_timeout(1500)
            pg.get_by_role("button", name=re.compile("^(Salvar alterações|Save changes)$")).first.click()
            pg.wait_for_timeout(8000)
            pg.goto("https://business.facebook.com/latest/inbox/automated_responses")
            pg.wait_for_timeout(9000)
            pg.keyboard.press("Escape")
            pg.get_by_role("link", name=re.compile("^(Editar|Edit)$")).first.click(force=True)
            pg.wait_for_timeout(6000)
            print(conta, "texto salvo:", pg.locator("textarea, [role=textbox]").first.inner_text()[:90])
            pg.goto("https://business.facebook.com/latest/inbox/automated_responses")
            pg.wait_for_timeout(9000)
            s = pg.locator("[role=switch]")
            print(conta, "automações:", s.count(), "ativa:", s.first.get_attribute("aria-checked") if s.count() else None)
        finally:
            ctx.close()


if __name__ == "__main__":
    main(sys.argv[1])
