"""Baixa em baixa qualidade os candidatos de candidatos.txt (id|perfil|likes|dur)
com likes >= MIN e monta folhas com 3 frames por video para conferir o formato.
Uso: python amostrar.py [min_likes]"""
import random
import subprocess
import sys
import time
from pathlib import Path

sis = Path(__file__).resolve().parent.parent  # _sistema (scripts ficam em _sistema/ferramentas): scripts e listas
base = sis.parent  # pasta principal
pasta = base / "_arquivo" / "amostras" / "cand"
pasta.mkdir(parents=True, exist_ok=True)
minimo = int(sys.argv[1]) if len(sys.argv) > 1 else 1000

vistos, lista = set(), []
for linha in (sis / "candidatos.txt").read_text(encoding="utf-8").splitlines():
    i, perfil, likes, _ = linha.split("|")
    if i in vistos or not likes.isdigit() or int(likes) < minimo:
        continue
    vistos.add(i)
    lista.append((i, perfil, int(likes)))

erros = 0
for n, (i, perfil, likes) in enumerate(lista, 1):
    destino = pasta / f"{perfil}_{i}.mp4"
    if destino.exists():
        continue
    r = subprocess.run(
        [sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "-f", "worst[vcodec!=none]/worst",
         "-o", str(destino), f"https://www.instagram.com/p/{i}/"],
        capture_output=True, text=True)
    msg = (r.stderr or "").strip().splitlines()
    print(f"{n}/{len(lista)} {perfil} {i} {'ok' if destino.exists() else msg[-1][:90] if msg else 'falhou'}", flush=True)
    if not destino.exists() and msg and ("rate" in msg[-1].lower() or "login" in msg[-1].lower()):
        erros += 1
        if erros >= 3:
            print("parando: limite do instagram")
            break
    time.sleep(random.uniform(2, 5))

# folhas: cada video vira uma linha com 3 frames (25/50/75 %) + nome
tiras = pasta / "tiras"
tiras.mkdir(exist_ok=True)
for v in sorted(pasta.glob("*.mp4")):
    t = tiras / (v.stem + ".jpg")
    if t.exists():
        continue
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                       capture_output=True, text=True).stdout.strip()
    try:
        dur = float(d)
    except ValueError:
        continue
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(v), "-vf",
                    f"fps=4/{dur:.2f},scale=150:266:force_original_aspect_ratio=decrease,pad=150:266,tile=4x1",
                    "-frames:v", "1", str(t)])
print("fim")
