"""Renderiza as 5 conversas de conversas.json em ../gerados/<nome>.mp4."""
import json
import subprocess
import sys
from pathlib import Path

base = Path(__file__).parent
saida = base.parent / "gerados"
saida.mkdir(exist_ok=True)
conversas = json.loads((base / "conversas.json").read_text(encoding="utf-8"))
npx = "npx.cmd" if sys.platform == "win32" else "npx"

for n, conv in enumerate(conversas, 1):
    destino = saida / f"{conv['nome']}.mp4"
    if destino.exists():
        print(f"ja existe {destino.name}", flush=True)
        continue
    subprocess.run([sys.executable, "-I", str(base / "gerar.py"), str(n)], check=True)
    subprocess.run([npx, "hyperframes", "render", ".", "-o", str(destino)], cwd=base, check=True)
    print(f"ok {destino.name}", flush=True)
