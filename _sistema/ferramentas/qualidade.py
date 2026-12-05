"""Ordena os videos por qualidade de imagem e separa os melhores.

Uso: python qualidade.py <filtro> <quantos> [id_obrigatorio ...]
Ex.: python qualidade.py flavinha_ 30 DgZ0tCsz__B

- Mede resolucao e nitidez (filtro blurdetect do ffmpeg, 1 frame por segundo;
  quanto menor o valor, mais nitido).
- Os melhores (mais os ids obrigatorios) ficam em videos/ e recortes/.
- Os outros vao para descartados/videos e descartados/recortes (nada e apagado).
- Grava a tabela em qualidade.txt.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sis = Path(__file__).resolve().parent.parent  # _sistema (scripts ficam em _sistema/ferramentas): scripts e listas
base = sis.parent  # pasta principal
filtro, quantos = sys.argv[1], int(sys.argv[2])
obrigatorios = set(sys.argv[3:])


def medir(p):
    info = json.loads(subprocess.run(
        ["ffprobe", "-v", "quiet", "-select_streams", "v:0", "-show_entries", "stream=height",
         "-of", "json", str(p)], capture_output=True, text=True).stdout)
    altura = info["streams"][0]["height"]
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(p), "-an", "-vf",
                        "fps=1,blurdetect,metadata=print:key=lavfi.blur", "-f", "null", "-"],
                       capture_output=True, text=True, errors="replace")
    vals = [float(v) for v in re.findall(r"lavfi\.blur=([0-9.]+)", r.stderr)]
    return altura, sum(vals) / len(vals) if vals else 99.0


videos = sorted(p for p in (base / "Originais" / "flavinha e testando").glob(f"{filtro}*.mp4") if ".fdash-" not in p.name)
notas = []
for p in videos:
    altura, blur = medir(p)
    notas.append((p, altura, blur))
    print(f"{p.name} {altura}p blur={blur:.2f}", flush=True)

notas.sort(key=lambda x: (-x[1], x[2]))
fica = [n for n in notas if any(i in n[0].name for i in obrigatorios)]
for n in notas:
    if len(fica) >= quantos:
        break
    if n not in fica:
        fica.append(n)
nomes_fica = {n[0].name for n in fica}

linhas = []
for pos, (p, altura, blur) in enumerate(notas, 1):
    status = "FICA" if p.name in nomes_fica else "descartado"
    linhas.append(f"{pos:3} {status:10} {altura}p blur={blur:.2f} {p.name}")
    if status == "descartado":
        for pasta in ("Originais/flavinha e testando", "1 - Recortes flavinha"):
            origem = base / pasta / p.name
            if origem.exists():
                destino = base / "_arquivo" / "descartados" / ("videos" if pasta.startswith("Originais") else "recortes")
                destino.mkdir(parents=True, exist_ok=True)
                shutil.move(str(origem), str(destino / p.name))
(sis / "qualidade.txt").write_text("\n".join(linhas), encoding="utf-8")
print(f"Ficaram {len(fica)}, descartados {len(notas) - len(fica)}. Tabela em qualidade.txt")
