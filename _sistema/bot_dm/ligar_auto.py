"""Liga (na lista) a 'Resposta automática' do Business Suite numa conta. Uso: python ligar_auto.py CONTA_CURTA"""
import re
import sys

from playwright.sync_api import sync_playwright

import bot_dm
from desligar_auto import carregar, estado

with sync_playwright() as p:
    conta = sys.argv[1]
    ctx = bot_dm.abrir(p, conta, False)
    pg = ctx.pages[0]
    try:
        carregar(pg)
        print(conta, "antes:", estado(pg))
        s = pg.locator("[role=switch]")
        for i in range(s.count()):
            if s.nth(i).get_attribute("aria-checked") != "true":
                s.nth(i).click(force=True)
                pg.wait_for_timeout(3000)
                conf = pg.get_by_role("button", name=re.compile("^(Ativar|Ligar|Turn on|Confirmar|Confirm)$"))
                if conf.count():
                    conf.first.click(force=True)
                    pg.wait_for_timeout(3000)
        carregar(pg)
        print(conta, "depois:", estado(pg))
        pg.screenshot(path=f"auto_{conta}.png")
    finally:
        ctx.close()
