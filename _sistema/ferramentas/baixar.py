"""Baixa ate META videos dos links em links.txt, devagar, para a pasta videos/.

Uso: python baixar.py
- Pula posts que sao so foto.
- Espera 5-15 s entre videos e 20 min a cada LOTE videos.
- Nao baixa de novo o que ja esta em baixados.txt (pode rodar de novo se parar).
"""
import random
import subprocess
import sys
import time
from pathlib import Path

import os
META = int(os.environ.get("META", "100"))
LOTE = 25
PAUSA_LOTE = 20 * 60

sis = Path(__file__).resolve().parent.parent  # _sistema (scripts ficam em _sistema/ferramentas): scripts e listas
base = sis.parent  # pasta principal
links = [l.strip() for l in (sis / os.environ.get("LINKS", "links_flavinha.txt")).read_text().splitlines() if l.strip()]
arquivo = sis / "baixados.txt"
log = sis / "log.txt"


def contar():
    return len(arquivo.read_text().splitlines()) if arquivo.exists() else 0


def escrever(msg):
    linha = time.strftime("%H:%M:%S ") + msg
    print(linha, flush=True)
    with log.open("a", encoding="utf-8") as f:
        f.write(linha + "\n")


feitos_sessao = 0
for i, url in enumerate(links, 1):
    if contar() >= META:
        break
    antes = contar()
    r = subprocess.run(
        [sys.executable, "-m", "yt_dlp", "--no-playlist", "--match-filter", "vcodec!=none",
         "--download-archive", str(arquivo), "--no-overwrites", "--quiet", "--no-warnings",
         "-o", str(base / "Originais" / "flavinha e testando" / (os.environ.get("PREFIXO", "") + "%(upload_date)s_%(id)s.%(ext)s")), url],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    erro = (r.stderr or "").strip().splitlines()
    if r.returncode == 0 and contar() == antes:
        escrever(f"[{i}] pulado {url} :: sem video ou ja baixado")
    elif r.returncode != 0:
        escrever(f"[{i}] pulado {url} :: {erro[-1] if erro else 'erro'}")
        if "rate-limit" in (r.stderr or "").lower() or "login required" in (r.stderr or "").lower():
            escrever("Instagram limitou. Parando. Rode de novo mais tarde.")
            break
    else:
        feitos_sessao += 1
        escrever(f"[{i}] ok {url} (total {contar()}/{META})")
        if feitos_sessao % LOTE == 0 and contar() < META:
            escrever(f"Pausa de {PAUSA_LOTE // 60} min")
            time.sleep(PAUSA_LOTE)
    time.sleep(random.uniform(5, 15))

escrever(f"Fim: {contar()} videos em videos/")
