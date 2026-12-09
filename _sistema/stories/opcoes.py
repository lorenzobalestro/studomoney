"""Gera opções de story (foto + 2 caixas de texto) por conta e a página Stories/escolher.html.

Uso: python _sistema/stories/opcoes.py [por_conta]
Saída: Stories/opcoes/<conta>/opNN.jpg (prévia 540x960) e Stories/opcoes/opcoes.json (foto e textos de cada opção).
A música entra só na hora de gerar o mp4 final (story.py).
"""
import json, os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont

BASE = str(__import__("pathlib").Path(__file__).resolve().parents[2])
W, H = 1080, 1920
F = "C:/Windows/Fonts/segoeuib.ttf"

TEXTOS = [  # variações da legenda dos stories já postados (04/12)
    ("bom dia meus amoresss vou retomar os testes às 10h", "pra quem ainda não consegui responder o direct, me chama no link da bio"),
    ("bom diaaa meus amores, volto com os testes às 10h", "quem ainda não respondi no direct, me chama pelo link da bio"),
    ("bom dia amoresss, retomo os testes às 9h30", "se eu ainda não te respondi no direct, me chama no link da bio"),
    ("bom dia meus amores vou voltar com os testes às 10h", "pra quem eu ainda não respondi o direct, me chama no link da bio"),
    ("bom diaaa amores, os testes voltam às 10h", "não consegui responder todo mundo no direct, me chama no link da bio"),
    ("bom dia meus amoresss, testes de volta às 11h", "quem ficou sem resposta no direct, me chama no link da bio"),
    ("bom dia amores, vou retomar os testes às 10h30", "pra quem ainda não consegui responder, me chama no link da bio"),
    ("bom diaaa meus amoresss, retomando os testes às 10h", "ainda não respondi o seu direct? me chama no link da bio"),
    ("bom dia meus amores, às 9h eu retomo os testes", "pra quem ainda não consegui responder o direct, chama no link da bio"),
    ("bom dia amoresss vou retomar os testes às 11h", "quem eu não consegui responder no direct, me chama no link da bio"),
    ("bom diaaa amores, volto com os testes às 10h30", "se ainda não te respondi o direct, me chama no link da bio"),
    ("bom dia meus amoresss, testes voltando às 10h", "pra quem ainda tá esperando resposta no direct, me chama no link da bio"),
]


def fotos(conta):
    d = json.load(open(os.path.join(BASE, "_sistema/estudio/dados.json"), encoding="utf-8"))
    pf = next(p for p in d["perfis"] if p["nome"] == conta)
    out = []
    for pasta in pf["capas"]:
        p = os.path.join(BASE, pasta)
        if os.path.isdir(p):
            out += [os.path.join(p, f) for f in sorted(os.listdir(p))
                    if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) and "chat" not in f.lower()]
    st = os.path.join(BASE, "Stories", conta)
    if os.path.isdir(st):
        out += [os.path.join(st, f) for f in sorted(os.listdir(st)) if f.lower().startswith("foto")]
    return out


def render(foto, t1, t2):
    img = Image.open(foto).convert("RGB")
    r = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    x0, y0 = (img.width - W) // 2, (img.height - H) // 2
    img = img.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA")

    def caixa(texto, cy, tam, larg):
        font = ImageFont.truetype(F, tam)
        linhas = textwrap.wrap(texto, larg)
        d0 = ImageDraw.Draw(img)
        alt_l = tam + 14
        ws = [d0.textlength(l, font=font) for l in linhas]
        camada = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(camada)
        top = cy - len(linhas) * alt_l // 2
        for i, w in enumerate(ws):
            x = (W - w) / 2
            y = top + i * alt_l
            d.rounded_rectangle((x - 26, y - 10, x + w + 26, y + alt_l + 4), 18, fill=(255, 255, 255, 245))
        for i, (l, w) in enumerate(zip(linhas, ws)):
            d.text(((W - w) / 2, top + i * alt_l - 4), l, font=font, fill=(0, 0, 0, 255))
        img.alpha_composite(camada)

    caixa(t1, 560, 50, 26)
    caixa(t2, 1380, 44, 30)
    return img.convert("RGB")


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    contas = (json.loads(open(os.path.join(BASE, "_sistema", "contas.json"), encoding="utf-8").read())
              if os.path.exists(os.path.join(BASE, "_sistema", "contas.json")) else {}).get("stories", [])
    saida = os.path.join(BASE, "Stories", "opcoes")
    tudo = {}
    for k, conta in enumerate(contas):
        fs = fotos(conta)
        os.makedirs(os.path.join(saida, conta), exist_ok=True)
        ops = []
        for i in range(n):
            foto = fs[i % len(fs)]
            t1, t2 = TEXTOS[(i + k * 3) % len(TEXTOS)]
            nome = f"op{i + 1:02d}.jpg"
            render(foto, t1, t2).resize((540, 960), Image.LANCZOS).save(os.path.join(saida, conta, nome), quality=85)
            ops.append({"id": f"{conta}/{nome}", "foto": os.path.relpath(foto, BASE), "texto1": t1, "texto2": t2})
        tudo[conta] = ops
        print(conta, len(fs), "fotos", len(ops), "opções")
    json.dump(tudo, open(os.path.join(saida, "opcoes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
