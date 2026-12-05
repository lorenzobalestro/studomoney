"""Baixa os reels mais vistos de cada perfil (de views.txt) para videos_novos/.
Uso: python novos.py perfil:quantos [perfil:quantos ...]
Nome do arquivo: <perfil>_<id>.mp4. Pausa entre videos; para se o Instagram limitar."""
import random, subprocess, sys, time
from pathlib import Path
sis = Path(__file__).resolve().parent.parent  # _sistema (scripts ficam em _sistema/ferramentas): scripts e listas
base = sis.parent  # pasta principal
pasta = base / "Originais" / "outros perfis"; pasta.mkdir(exist_ok=True)
linhas = [l.split("\t") for l in (sis / "views.txt").read_text().splitlines()]
fila = []
for arg in sys.argv[1:]:
    perfil, n = arg.split(":")
    fila += [(int(v), u, i) for v, u, i in linhas if u == perfil][: int(n)]
for k, (v, u, i) in enumerate(fila, 1):
    if list(pasta.glob(f"{u}_{i}.*")):
        continue
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "--match-filter", "vcodec!=none",
                        "-o", str(pasta / f"{u}_{i}.%(ext)s"), f"https://www.instagram.com/reel/{i}/"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    erro = r.stderr.strip().splitlines()[-1][:90] if r.stderr.strip() else ""
    print(f"{k}/{len(fila)} {u} {i} {v} {'ERRO ' + erro if erro else 'ok'}", flush=True)
    if "rate" in erro.lower() or "login required" in erro.lower():
        print("parei: limite do instagram"); break
    time.sleep(random.uniform(5, 12))
