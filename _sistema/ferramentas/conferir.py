"""Gera folhas de contato para conferir o formato dos videos.

Uso: python conferir.py [filtro]
Para cada video em videos/ (cujo nome contem o filtro), pega 3 frames
(30%, 55% e 80% da duracao) e monta folhas em conferir/folha_N.jpg,
8 videos por folha, um video por linha, com o numero do video na lista.
A lista numerada fica em conferir/lista.txt.
"""
import json
import subprocess
import sys
from pathlib import Path

sis = Path(__file__).resolve().parent.parent  # _sistema (scripts ficam em _sistema/ferramentas): scripts e listas
base = sis.parent  # pasta principal
saida = base / "_arquivo" / "conferir"
saida.mkdir(exist_ok=True)
filtro = sys.argv[1] if len(sys.argv) > 1 else ""
videos = sorted(p for p in (base / "Originais" / "flavinha e testando").glob("*.mp4") if filtro in p.name)
(saida / "lista.txt").write_text("\n".join(f"{i} {p.name}" for i, p in enumerate(videos)), encoding="utf-8")


def duracao(p):
    r = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", str(p)],
                       capture_output=True, text=True)
    return float(json.loads(r.stdout)["format"]["duration"])


tmp = saida / "tmp"
tmp.mkdir(exist_ok=True)
POR_FOLHA = 8
for f in range(0, len(videos), POR_FOLHA):
    linhas = []
    for i, p in enumerate(videos[f:f + POR_FOLHA], f):
        d = duracao(p)
        quadros = []
        for k, frac in enumerate((0.3, 0.55, 0.8)):
            q = tmp / f"{i}_{k}.jpg"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(d * frac), "-i", str(p), "-frames:v", "1",
                            "-vf", f"scale=180:320,drawtext=text='{i}':x=5:y=5:fontsize=36:fontcolor=yellow:box=1:boxcolor=black",
                            str(q)])
            quadros.append(q)
        linha = tmp / f"linha_{i}.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "error", *sum([["-i", str(q)] for q in quadros], []),
                        "-filter_complex", "hstack=inputs=3", str(linha)])
        linhas.append(linha)
    folha = saida / f"folha_{f // POR_FOLHA}.jpg"
    if len(linhas) == 1:
        linhas[0].replace(folha)
    else:
        # duas colunas de 4 videos
        metade = (len(linhas) + 1) // 2
        cols = []
        for c, grupo in enumerate((linhas[:metade], linhas[metade:])):
            if not grupo:
                continue
            col = tmp / f"col_{f}_{c}.jpg"
            if len(grupo) == 1:
                col.write_bytes(grupo[0].read_bytes())
            else:
                subprocess.run(["ffmpeg", "-y", "-v", "error", *sum([["-i", str(x)] for x in grupo], []),
                                "-filter_complex", f"vstack=inputs={len(grupo)}", str(col)])
            cols.append(col)
        if len(cols) == 2 and len(linhas[:metade]) != len(linhas[metade:]):
            # iguala altura com pad
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(cols[0]), "-i", str(cols[1]),
                            "-filter_complex", "[1]pad=iw:ih+320[b];[0][b]hstack", str(folha)])
        elif len(cols) == 2:
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(cols[0]), "-i", str(cols[1]),
                            "-filter_complex", "hstack", str(folha)])
        else:
            cols[0].replace(folha)
    print(folha)
