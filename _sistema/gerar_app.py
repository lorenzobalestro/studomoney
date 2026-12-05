"""Gera ../Organizador.html: lista todos os videos das pastas e toca no navegador.
Rode de novo sempre que mexer nas pastas (o atalho da area de trabalho ja faz isso)."""
import json
import re
from pathlib import Path

sis = Path(__file__).parent
base = sis.parent

SECOES = [
    ("6 - Videos prontos", "Vídeos prontos", "Montados: intro + conversa + música. Prontos para usar."),
    ("6 - Videos prontos/capa cabelo", "Prontos: capa cabelo", "10 conversas com a capa só do cabelo."),
    ("6 - Videos prontos/capa corpo", "Prontos: capa corpo", "10 conversas com a capa de corpo todo."),
    ("6 - Videos prontos/capa beijo", "Prontos: capa beijo", "10 conversas com a capa mandando beijo."),
    ("1 - Recortes flavinha", "Recortes da flavinha", "Formato exato, só da flavinha. Ordem: mais visto primeiro."),
    ("2 - Recortes mesmo formato (outros perfis)", "Mesmo formato (outros perfis)", "WhatsApp escuro com zoom, mas de outros perfis."),
    ("3 - Recortes formato parecido", "Formato parecido", "Prints de conversa ou tema claro."),
    ("4 - Selfies espelho", "Selfies no espelho", "Do Pinterest, rosto escondido. Para a intro."),
    ("5 - Estilo cabelo", "Estilo cabelo", "Do Pinterest, parecidos com a capa de cabelo da flavinha."),
    ("Originais/flavinha e testando", "Originais: flavinha e testando", "Vídeos inteiros, antes do recorte."),
    ("Originais/outros perfis", "Originais: outros perfis", "Vídeos inteiros, antes do recorte."),
    ("_arquivo/amostras/cand", "A conferir (amostras)", "Amostras de outros perfis, ainda não analisadas."),
]


def info(p):
    nome = p.stem
    m = re.match(r"^(\d{3})_([^_]+)_(.*)$", nome)
    rank, views, resto = (m.group(1), m.group(2), m.group(3)) if m else ("", "", nome)
    pin = re.search(r"_pin_(\d+)$", nome)
    if pin:
        link = f"https://www.pinterest.com/pin/{pin.group(1)}/"
    else:
        ig = re.search(r"_([A-Za-z0-9_-]{11})$", nome)
        link = f"https://www.instagram.com/reel/{ig.group(1)}/" if ig else ""
    perfil = resto.split("_")[0] if not pin else "pinterest"
    return {"arq": p.relative_to(base).as_posix(), "nome": nome, "rank": rank, "views": views,
            "perfil": perfil, "link": link, "mb": round(p.stat().st_size / 1e6, 1)}


dados = []
for pasta, titulo, desc in SECOES:
    d = base / pasta
    vids = sorted(d.glob("*.mp4")) if d.exists() else []
    dados.append({"id": pasta, "titulo": titulo, "desc": desc, "videos": [info(v) for v in vids]})

html = (sis / "app_modelo.html").read_text(encoding="utf-8").replace("/*DADOS*/[]", json.dumps(dados, ensure_ascii=False))
(base / "Organizador.html").write_text(html, encoding="utf-8")
print("Organizador.html:", sum(len(s["videos"]) for s in dados), "videos")
