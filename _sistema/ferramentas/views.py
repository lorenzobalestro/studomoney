"""Le views.json (perfil -> [[id, views_texto]]) e imprime ranking. Uso: python views.py [min_views]"""
import json
import sys
from pathlib import Path


def num(t):
    t = t.replace("\xa0", " ").strip().replace(".", "")
    if t.endswith(" mi"):
        return int(float(t[:-3].replace(",", ".")) * 1_000_000)
    if t.endswith(" mil"):
        return int(float(t[:-4].replace(",", ".")) * 1_000)
    return int(t) if t.isdigit() else 0


d = json.loads((Path(__file__).resolve().parent.parent / "views.json").read_text(encoding="utf-8"))
minimo = int(sys.argv[1]) if len(sys.argv) > 1 else 0
lista = sorted(((num(v), u, i) for u, l in d.items() for i, v in l), reverse=True)
for n, u, i in lista:
    if n >= minimo:
        print(f"{n}\t{u}\t{i}")
