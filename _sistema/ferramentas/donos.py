"""Descobre o perfil (dono) de cada post de busca_ids.txt. Grava donos.txt: id|perfil|likes|duracao."""
import subprocess, sys, time, random, os
from pathlib import Path
sis = Path(__file__).resolve().parent.parent  # _sistema (scripts ficam em _sistema/ferramentas)
base = sis.parent  # pasta principal
ids = (sis / os.environ.get("IDS","busca_ids.txt")).read_text().split()[: int(sys.argv[1]) if len(sys.argv) > 1 else None]
saida = sis / "donos.txt"
feitos = {l.split("|")[0] for l in saida.read_text(encoding="utf-8").splitlines()} if saida.exists() else set()
erros_seguidos = 0
for i, pid in enumerate(ids):
    if pid in feitos:
        continue
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "--skip-download", "--no-warnings", "--print",
                        "%(id)s|%(channel)s|%(like_count)s|%(duration)s", f"https://www.instagram.com/p/{pid}/"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    linha = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else f"{pid}|ERRO|{(r.stderr.strip().splitlines() or ['?'])[-1][:60]}"
    if "rate" in r.stderr.lower() or "login required" in r.stderr.lower():
        erros_seguidos += 1
        if erros_seguidos >= 3:
            print("parei: limite do instagram"); break
    else:
        erros_seguidos = 0
    with saida.open("a", encoding="utf-8") as f:
        f.write(linha + "\n")
    print(i, linha, flush=True)
    time.sleep(random.uniform(1, 3))
