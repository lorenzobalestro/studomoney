"""Celular no PC: espelha o Android ligado no USB (scrcpy) e deixa o Claude mexer nele (adb).

O scrcpy ja traz o adb junto. O instalar.ps1 instala os dois pelo winget.
"""
import os
import shutil
import subprocess
from pathlib import Path

SEM_JANELA = 0x08000000 if os.name == "nt" else 0


def _achar(nome):
    exe = shutil.which(nome)
    if exe:
        return exe
    pac = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Packages"
    for f in pac.glob(f"Genymobile.scrcpy*/**/{nome}.exe"):
        return str(f)
    return None


def scrcpy():
    return _achar("scrcpy")


def adb():
    return _achar("adb")


def estado():
    """{instalado, aparelhos: [{serial, status, modelo}]}. status 'unauthorized' = falta aceitar no celular."""
    a = adb()
    if not a:
        return {"instalado": False, "aparelhos": []}
    try:
        r = subprocess.run([a, "devices", "-l"], capture_output=True, timeout=10, creationflags=SEM_JANELA)
        linhas = r.stdout.decode("utf-8", "replace").splitlines()[1:]
    except Exception:  # noqa: BLE001
        linhas = []
    aps = []
    for l in linhas:
        p = l.split()
        if len(p) >= 2:
            modelo = next((x.split(":", 1)[1] for x in p if x.startswith("model:")), "")
            aps.append({"serial": p[0], "status": p[1], "modelo": modelo.replace("_", " ")})
    return {"instalado": True, "aparelhos": aps}


def abrir():
    s = scrcpy()
    if not s:
        raise RuntimeError("scrcpy não instalado. Rode instalar.ps1 (ou: winget install Genymobile.scrcpy)")
    e = estado()
    if not e["aparelhos"]:
        raise RuntimeError("Nenhum celular no USB. Ligue o cabo e ative a Depuração USB nas Opções do desenvolvedor.")
    if all(x["status"] == "unauthorized" for x in e["aparelhos"]):
        raise RuntimeError("Desbloqueie o celular e toque em Permitir em \"Permitir depuração USB?\" (marque Sempre permitir).")
    subprocess.Popen([s, "--stay-awake", "--window-title", "Celular"], cwd=str(Path(s).parent))
    return {"ok": True}
