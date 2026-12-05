"""Tira a intro (selfie com legenda) de cada video e deixa so a conversa com zoom.

Uso: python recortar.py [filtro]
- Acha o primeiro corte de cena nos primeiros 10 s (fim da selfie).
- Se nao achar corte, nao recorta e avisa (confira o video na mao).
- Salva em recortes/ (ou na pasta da variavel SAIDA) com o mesmo nome. Pula os que ja existem.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

sis = Path(__file__).resolve().parent.parent  # _sistema (scripts ficam em _sistema/ferramentas): scripts e listas
base = sis.parent  # pasta principal
origem = base / os.environ.get("PASTA", "Originais/flavinha e testando")
saida = base / os.environ["SAIDA"] if "SAIDA" in os.environ else (
    base / "1 - Recortes flavinha" if origem.name == "flavinha e testando" else origem / "recortes")
saida.mkdir(exist_ok=True)
filtro = sys.argv[1] if len(sys.argv) > 1 else ""


def primeiro_corte(p, limiar, segundos):
    r = subprocess.run(["ffmpeg", "-v", "info", "-t", str(segundos), "-i", str(p), "-an",
                        "-vf", f"select='gt(scene,{limiar})',showinfo", "-f", "null", "-"],
                       capture_output=True, text=True, errors="replace")
    tempos = re.findall(r"pts_time:([0-9.]+)", r.stderr)
    return float(tempos[0]) if tempos else None


def fim_da_intro(p):
    # Corte forte (selfie clara -> conversa). Se a selfie for escura o corte e
    # mais suave, entao tenta um limiar menor so nos primeiros 8 s.
    # Algumas selfies (testedefidelidade.profissional) duram ate ~20 s.
    for limiar, segundos in ((0.25, 10), (0.08, 8), (0.05, 20)):
        t = primeiro_corte(p, limiar, segundos)
        if t is not None:
            return t
    return None


for p in sorted(origem.glob("*.mp4")):
    if filtro not in p.name:
        continue
    destino = saida / p.name
    if destino.exists():
        continue
    t = fim_da_intro(p)
    if t is None:
        print(f"SEM CORTE {p.name} (nao recortado)")
        continue
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t + 0.05:.2f}", "-i", str(p),
                    "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(destino)])
    print(f"ok {p.name} (intro de {t:.1f}s removida)")
