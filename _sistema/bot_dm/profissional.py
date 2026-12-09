"""Passa conta pra Criador de conteúdo. Uso: python profissional.py pasta"""
import os, re, sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    c=p.chromium.launch_persistent_context(os.path.join(os.environ['LOCALAPPDATA'],'FIDEStu','contas',sys.argv[1]),executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=False,locale='pt-BR',args=['--window-position=-2400,0'])
    g=c.pages[0]; g.goto('https://www.instagram.com/accounts/convert_to_professional_account/'); g.wait_for_timeout(9000)
    try:
        g.get_by_text('Criador de conteúdo', exact=True).first.click(); g.wait_for_timeout(1500)
        for i in range(6):
            t=g.locator('main, [role=dialog]').last.inner_text()[:250].replace('\n',' | '); print(i, t)
            if i==1 or 'categoria' in t.lower():
                r=g.locator('input[type=radio], [role=radio]')
                if r.count(): r.first.click(force=True); g.wait_for_timeout(1000)
            if i>=3: print("BOTOES", g.locator("[role=dialog] [role=button], [role=dialog] button").all_inner_texts())
            b=g.get_by_role('button', name=re.compile('^(Avançar|Concluir|Concluído|Continuar|OK|Mudar.*|Trocar.*|Mudar para.*)$'))
            if not b.count(): break
            b.last.click(); g.wait_for_timeout(5000)
    except Exception as e: print('ERRO', str(e).splitlines()[0])
    g.goto('https://www.instagram.com/accounts/edit/'); g.wait_for_timeout(6000)
    print('FIM', 'profissional' in g.locator('body').inner_text().lower())
    c.close()
