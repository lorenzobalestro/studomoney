"""Reprograma no Business Suite os reels programados das contas antigas,
espalhando os 8 do dia em horários com 2h+ de distância (madrugada, manhã, tarde, noite).
Mantém o mesmo dia; só troca o horário (k-ésimo horário antigo do dia -> k-ésimo novo).

Uso: python reprogramar.py CONTA_CURTA [--max N] [--seco]
"""
import argparse
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

import bot_dm

SECO_DIALOGO = False

BASE = Path(__file__).resolve().parent
AGEND = BASE.parent / "agendamentos.json"

_CFG = json.loads((Path(__file__).resolve().parents[1] / "contas.json").read_text(encoding="utf-8")) if (Path(__file__).resolve().parents[1] / "contas.json").exists() else {}
IDS = {k: tuple(v) for k, v in _CFG.get("business", {}).items()}  # curto -> (business_id, asset_id)
ANTIGOS = _CFG.get("horarios_antigos", {})
NOVOS = _CFG.get("horarios_curto", {})
MESES = {m: i + 1 for i, m in enumerate(["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
                                         "agosto", "setembro", "outubro", "novembro", "dezembro"])}


MESES_EN = {m: i + 1 for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])}


def url(conta):
    b, a = IDS[conta]
    return f"https://business.facebook.com/latest/posts/scheduled_posts?asset_id={a}&business_id={b}"


def linhas(pg):
    """[(indice_linha, 'AAAA-MM-DD', 'HH:MM')] dos programados visíveis."""
    out = []
    rows = pg.locator("[role=row]")
    for i in range(rows.count()):
        t = rows.nth(i).inner_text()
        m = re.search(r"(\d{1,2}) de (\w+)\s+(\d{2}:\d{2})", t)
        if m and m.group(2).lower() in MESES:
            out.append((i, f"2026-{MESES[m.group(2).lower()]:02d}-{int(m.group(1)):02d}", m.group(3)))
            continue
        m = re.search(r"([A-Z][a-z]{2}) (\d{1,2}), (\d{1,2}):(\d{2})(am|pm)", t)  # inglês: Dec 13, 12:10pm
        if m and m.group(1) in MESES_EN:
            h = int(m.group(3)) % 12 + (12 if m.group(5) == "pm" else 0)
            out.append((i, f"2026-{MESES_EN[m.group(1)]:02d}-{int(m.group(2)):02d}", f"{h:02d}:{m.group(4)}"))
    return out


def carregar(pg, conta):
    pg.goto(url(conta))
    pg.get_by_text(re.compile("^(Data programada|Date scheduled)$")).first.wait_for(timeout=60000)
    pg.wait_for_timeout(4000)
    # fecha tour/avisos que cobrem a tela
    for _ in range(3):
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(300)
    for nome in ("Close", "Fechar", "Got it", "Entendi", "Not now", "Agora não"):
        b = pg.get_by_role("button", name=nome, exact=True)
        for i in range(b.count()):
            try:
                b.nth(i).click(timeout=1500)
            except Exception:  # noqa: BLE001
                pass
    # rola a tabela pra carregar tudo
    for _ in range(12):
        pg.mouse.move(430, 600)
        pg.mouse.wheel(0, 3000)
        pg.wait_for_timeout(700)


def reprogramar_linha(pg, idx, hora):
    row = pg.locator("[role=row]").nth(idx)
    row.scroll_into_view_if_needed()
    row.locator("text=Comente").first.click()
    pg.wait_for_timeout(3500)
    painel = pg.get_by_text(re.compile("^(Detalhes do post|Post details)$")).first
    painel.wait_for(timeout=20000)
    # botão "..." do painel de detalhes (o que fica ao lado de "Visão geral do post")
    pg.get_by_text(re.compile("^(Visão geral do post|Post overview)$")).first.locator(
        "xpath=ancestor::*[.//*[@role='button']][1]").get_by_role("button").first.click()
    pg.wait_for_timeout(1500)
    pg.locator("[role=menuitem]").filter(has_text=re.compile("Reprogramar post|Reschedule post")).click()
    pg.wait_for_timeout(2500)
    d = pg.locator("[role=dialog]").last
    if SECO_DIALOGO:
        print(d.inner_text().replace("\n", " | "))
        print([(i.get_attribute("aria-label"), i.input_value()) for i in d.locator("input").all()])
        raise SystemExit
    h, m = hora.split(":")
    ingles = d.locator("input[aria-label='hours']").count() > 0
    campos = (("hours", h), ("minutes", m)) if ingles else (("horas", h), ("minutos", m))
    if ingles:
        hh = int(h)
        campos = (("hours", f"{(hh % 12) or 12:02d}"), ("minutes", m), ("meridiem", "PM" if hh >= 12 else "AM"))
    for nome, val in campos:
        campo = d.locator(f"input[aria-label='{nome}']")
        campo.click()
        pg.keyboard.press("Control+A")
        pg.keyboard.type(val)
        pg.wait_for_timeout(400)
    d.get_by_role("button", name=re.compile("^(Reagendar|Reschedule)$")).click()
    pg.wait_for_timeout(5000)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("conta", choices=IDS)
    ap.add_argument("--max", type=int, default=999)
    ap.add_argument("--seco", action="store_true")
    a = ap.parse_args()
    antigos, novos = ANTIGOS[a.conta], NOVOS[a.conta]
    feitos = 0
    with sync_playwright() as p:
        ctx = bot_dm.abrir(p, a.conta, False)
        pg = ctx.pages[0]
        try:
            pg.goto("https://business.facebook.com/latest/")
            pg.wait_for_timeout(8000)
            if "loginpage" in pg.url:
                pg.locator("[role=button],button,a").filter(has_text="Continuar com o Instagram").first.click(force=True)
                pg.wait_for_timeout(12000)
            erros = 0
            while feitos < a.max:
                carregar(pg, a.conta)
                pend = [(i, d, h) for i, d, h in linhas(pg) if h in antigos]
                if a.seco:
                    for i, d, h in pend:
                        print(d, h, "->", novos[antigos.index(h)])
                    break
                if not pend:
                    break
                i, d, h = pend[0]
                novo = novos[antigos.index(h)]
                try:
                    reprogramar_linha(pg, i, novo)
                    feitos += 1
                    bot_dm.log(f"reprogramar {a.conta}: {d} {h} -> {novo}")
                    atualizar_json(a.conta, d, h, novo)
                except Exception as e:  # noqa: BLE001
                    erros += 1
                    bot_dm.log(f"reprogramar {a.conta}: falhou {d} {h}: {str(e).splitlines()[0]}")
                    if erros >= 4:
                        break
        finally:
            ctx.close()
    print(a.conta, "reprogramados:", feitos)


def atualizar_json(conta, data, hora, nova):
    import os, time as _t
    trava = AGEND.with_suffix(".lock")
    for _ in range(200):  # várias contas rodando juntas: uma escreve por vez
        try:
            fd = os.open(trava, os.O_CREAT | os.O_EXCL)
            break
        except FileExistsError:
            _t.sleep(0.1)
    else:
        fd = None
    try:
        _atualizar(conta, data, hora, nova)
    finally:
        if fd is not None:
            os.close(fd)
            trava.unlink(missing_ok=True)


def _atualizar(conta, data, hora, nova):
    usuario = bot_dm.CONTAS[conta]
    ag = json.loads(AGEND.read_text(encoding="utf-8"))
    for x in ag:
        if x["conta"] == usuario and x["data"] == data and x["hora"] == hora and x["status"] == "agendado":
            x["hora"] = nova
            break
    AGEND.write_text(json.dumps(ag, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
