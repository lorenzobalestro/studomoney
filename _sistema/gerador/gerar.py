"""Monta o index.html (HyperFrames) de uma conversa de conversas.json.

Uso: python gerar.py <numero da conversa, 1-5>
Depois: npx hyperframes render (ver renderizar.py, que faz as 5).

Visual copiado dos videos de recortes/: tema escuro do WhatsApp, fundo com a
conversa borrada, e cada mensagem sozinha em destaque com barra de reacoes em
cima e menu embaixo (como ao segurar o dedo na mensagem).
"""
import html
import json
import random
import sys
from pathlib import Path

base = Path(__file__).parent
conversas = json.loads((base / "conversas.json").read_text(encoding="utf-8"))
conv = conversas[int(sys.argv[1]) - 1]
rnd = random.Random(conv["nome"])  # semente fixa: mesmo resultado sempre

# ---------- tempos ----------
msgs = conv["msgs"]
dur = [min(3.2, max(2.0, 1.9 + len(t) * 0.03)) for _, t in msgs]
# ajusta para ficar entre 40 e 60 s
total = sum(dur)
if total < 42:
    dur = [d * 42 / total for d in dur]
elif total > 58:
    dur = [d * 58 / total for d in dur]
inicio = []
t = 0.0
for d in dur:
    inicio.append(round(t, 3))
    t += d
TOTAL = round(t + 0.4, 2)

# horario: comeca em conv["hora"] e anda 0-2 min por mensagem
h, m = map(int, conv["hora"].split(":"))
horas = []
for _ in msgs:
    horas.append(f"{h:02d}:{m:02d}")
    m += rnd.choice([0, 0, 1, 1, 2])
    if m >= 60:
        h, m = (h + 1) % 24, m - 60

# ---------- icones ----------
ICON = {
    "Favoritar": '<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8L3.5 9.7l5.9-.9z"/>',
    "Responder": '<path d="M10 6L4 12l6 6"/><path d="M4 12h9a7 7 0 017 7"/>',
    "Encaminhar": '<path d="M14 6l6 6-6 6"/><path d="M20 12h-9a7 7 0 00-7 7"/>',
    "Copiar": '<rect x="8" y="8" width="11" height="13" rx="2"/><path d="M5 16V5a2 2 0 012-2h8"/>',
    "Editar": '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
    "Dados": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6"/><path d="M12 7.5v.5"/>',
    "Apagar": '<path d="M4 6h16"/><path d="M9 6V4h6v2"/><path d="M6 6l1 14h10l1-14"/><path d="M10 10v7M14 10v7"/>',
}
MENU_RECEBIDA = ["Favoritar", "Responder", "Encaminhar", "Copiar", "Apagar"]
MENU_ENVIADA = ["Responder", "Encaminhar", "Copiar", "Editar", "Dados", "Apagar"]
TICKS = ('<svg class="ticks" viewBox="0 0 18 11"><path d="M1 6l3 3 6-7.5M7.5 8.5l1 1 7.5-8.5" '
         'fill="none" stroke="#53bdeb" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
EMOJIS = "👍 ❤️ 😂 😮 😢 🙏".split()


def menu(lado):
    itens = MENU_ENVIADA if lado == "e" else MENU_RECEBIDA
    linhas = []
    for nome in itens:
        cls = "item red" if nome == "Apagar" else "item"
        linhas.append(f'<div class="{cls}"><span>{nome}</span><svg viewBox="0 0 24 24">{ICON[nome]}</svg></div>')
    return ('<div class="menu"><div class="grupo">' + "".join(linhas) +
            '</div><div class="grupo mais"><div class="item"><span>Mais...</span></div></div></div>')


# ---------- fundo: conversa inteira borrada ----------
fundo = []
y = 0
while y < 5200:
    lado = rnd.choice(["e", "r"])
    w = rnd.randint(260, 760)
    hgt = rnd.choice([96, 96, 150, 210])
    x = 1080 - 60 - w if lado == "e" else 60
    cor = "#0b5c49" if lado == "e" else "#2a2c2e"
    fundo.append(f'<div class="fb" style="left:{x}px;top:{y}px;width:{w}px;height:{hgt}px;background:{cor}"></div>')
    y += hgt + rnd.randint(18, 70)

# ---------- mensagens ----------
cartoes = []
tweens = []
desloc = 0
for i, ((lado, texto), s, d) in enumerate(zip(msgs, inicio, dur)):
    topo = rnd.randint(175, 265)
    extra = (f'<span class="hora">{horas[i]}</span>{TICKS}' if lado == "e"
             else f'<span class="hora">{horas[i]}</span>')
    reacoes = "".join(f"<span>{e}</span>" for e in EMOJIS) + '<span class="mais-r">+</span>'
    cartoes.append(f'''
      <div id="m{i}" class="clip msg {'env' if lado == 'e' else 'rec'}" data-start="{s}" data-duration="{round(d + 0.35, 3)}" data-track-index="{2 + i % 2}">
        <div class="card" id="c{i}" style="top:{topo}px">
          <div class="reacoes">{reacoes}</div>
          <div class="balao"><span class="txt">{html.escape(texto)}</span><span class="meta">{extra}</span></div>
          {menu(lado)}
        </div>
      </div>''')
    if i == 0:
        tweens.append(f'tl.set("#c{i}", {{opacity: 1, scale: 1, y: 0}}, 0);')
    else:
        tweens.append(f'tl.fromTo("#c{i}", {{opacity: 0, scale: 0.94, y: 24}}, '
                      f'{{opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "power2.out"}}, {s});')
    tweens.append(f'tl.to("#c{i}", {{opacity: 0, scale: 0.97, duration: 0.3, ease: "power1.in"}}, {round(s + d, 3)});')
    if i > 0:
        desloc += rnd.randint(160, 300)
        tweens.append(f'tl.to("#fundo-in", {{y: {-desloc}, duration: 0.6, ease: "power2.inOut"}}, {round(s - 0.15, 3)});')

doc = f'''<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #0b141a; }}
      #root {{ position: relative; width: 100%; height: 100%; font-family: Inter, sans-serif; color: #fff; }}
      #fundo {{ position: absolute; inset: 0; overflow: hidden; }}
      #fundo-in {{ position: absolute; left: 0; top: 0; width: 1080px; height: 5400px;
        filter: blur(26px) brightness(0.6); }}
      .fb {{ position: absolute; border-radius: 28px; }}
      #veu {{ position: absolute; inset: 0; background: rgba(0, 0, 0, 0.25); }}
      .msg {{ position: absolute; inset: 0; }}
      .card {{ position: absolute; display: flex; flex-direction: column; gap: 26px; opacity: 0; }}
      .rec .card {{ left: 70px; align-items: flex-start; transform-origin: left center; }}
      .env .card {{ right: 70px; align-items: flex-end; transform-origin: right center; }}
      .reacoes {{ display: flex; align-items: center; gap: 30px; padding: 26px 34px;
        background: rgba(38, 40, 42, 0.94); border-radius: 80px; font-size: 64px; line-height: 1; }}
      .mais-r {{ width: 72px; height: 72px; border-radius: 50%; background: #5a5c5e; color: #c9c9c9;
        font-size: 56px; display: flex; align-items: center; justify-content: center; }}
      .balao {{ max-width: 780px; padding: 22px 30px 18px; border-radius: 26px; font-size: 42px;
        line-height: 1.28; display: flex; flex-wrap: wrap; align-items: flex-end; column-gap: 22px; }}
      .rec .balao {{ background: #2a2c2e; }}
      .env .balao {{ background: #005c4b; }}
      .meta {{ margin-left: auto; display: flex; align-items: center; gap: 8px; font-size: 29px;
        color: rgba(255, 255, 255, 0.6); transform: translateY(4px); }}
      .ticks {{ width: 34px; height: 22px; }}
      .menu {{ width: 660px; display: flex; flex-direction: column; gap: 14px; }}
      .grupo {{ background: rgba(40, 42, 44, 0.96); border-radius: 28px; overflow: hidden; }}
      .item {{ display: flex; align-items: center; justify-content: space-between; height: 106px;
        padding: 0 42px; font-size: 41px; border-bottom: 1.5px solid rgba(255, 255, 255, 0.09); }}
      .grupo .item:last-child {{ border-bottom: none; }}
      .item svg {{ width: 50px; height: 50px; fill: none; stroke: #fff; stroke-width: 1.6;
        stroke-linecap: round; stroke-linejoin: round; }}
      .red {{ color: #ff453a; }}
      .red svg {{ stroke: #ff453a; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <div id="fundo"><div id="fundo-in">{"".join(fundo)}</div><div id="veu"></div></div>
      {"".join(cartoes)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in tweens).strip()}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
(base / "index.html").write_text(doc, encoding="utf-8")
print(f"{conv['nome']}: {len(msgs)} mensagens, {TOTAL}s")
