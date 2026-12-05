"""Poe o ranking de views no nome dos recortes: 001_504mil_flavinha_..._ID.mp4
Mais visto = 001. Views vem de views.txt (views, perfil, id). Pode rodar de novo:
o prefixo antigo e trocado. Uso: python organizar.py [pasta ...]"""
import re
import sys
from pathlib import Path

sis = Path(__file__).resolve().parent.parent  # _sistema (scripts ficam em _sistema/ferramentas): scripts e listas
base = sis.parent  # pasta principal
views = {}
for linha in (sis / "views.txt").read_text().splitlines():
    v, _, i = linha.split("\t")
    views[i] = int(v)


def texto(v):
    if v >= 1_000_000:
        return f"{v / 1_000_000:.1f}".replace(".", ",").replace(",0", "") + "mi"
    if v >= 1_000:
        return f"{round(v / 1000)}mil"
    return str(v)


for pasta in sys.argv[1:] or ["1 - Recortes flavinha", "2 - Recortes mesmo formato (outros perfis)", "3 - Recortes formato parecido"]:
    arquivos = []
    for p in (base / pasta).glob("*.mp4"):
        nome = re.sub(r"^\d{3}_[^_]+_", "", p.name)
        vid = next((i for i in views if nome.endswith(f"_{i}.mp4")), None)
        arquivos.append((views.get(vid, 0), nome, p))
    arquivos.sort(key=lambda x: -x[0])
    for pos, (v, nome, p) in enumerate(arquivos, 1):
        novo = p.with_name(f"{pos:03d}_{texto(v) if v else 'semviews'}_{nome}")
        if novo != p:
            p.rename(novo)
    print(pasta, len(arquivos), "videos;", sum(1 for a in arquivos if not a[0]), "sem views")
