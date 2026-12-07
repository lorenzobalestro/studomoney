"""Abre o Estudio de Recortes: liga o servidor local e abre a janela (Edge em modo app).
Fecha sozinho quando a janela fecha e nao ha video sendo montado."""
import os
import subprocess
import sys
import time
import traceback
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
PORTA = 8765
URL = f"http://127.0.0.1:{PORTA}/"
PERFIL = Path(os.environ.get("LOCALAPPDATA", str(AQUI))) / "EstudioRecortes" / "janela"


def vivo():
    try:
        with urllib.request.urlopen(URL + "api/ping", timeout=1.5) as r:
            return b"estudio" in r.read()
    except Exception:
        return False


def edge():
    for p in [os.environ.get("ProgramFiles(x86)", ""), os.environ.get("ProgramFiles", ""), os.environ.get("LOCALAPPDATA", "")]:
        f = Path(p) / "Microsoft" / "Edge" / "Application" / "msedge.exe"
        if f.exists():
            return str(f)
    return "msedge"


def abrir_janela():
    PERFIL.mkdir(parents=True, exist_ok=True)
    subprocess.Popen([edge(), f"--app={URL}", f"--user-data-dir={PERFIL}", "--window-size=1440,920",
                      "--no-first-run", "--no-default-browser-check", "--disable-features=Translate"])


def main():
    reiniciado = "--reiniciado" in sys.argv  # veio do reinicio automatico: a janela ja esta aberta
    if vivo():
        if not reiniciado:
            abrir_janela()
        return
    import servidor
    srv = servidor.iniciar(PORTA)
    if not reiniciado:
        abrir_janela()
    inicio = time.time()
    while True:
        time.sleep(4)
        if servidor.precisa_reiniciar():
            servidor.reiniciar(srv, [sys.argv[0], "--reiniciado"])
        parado = time.time() - max(servidor.ultimo_ping[0], inicio)
        if parado > 120 and not servidor.ocupado():
            break


try:
    main()
except Exception:
    (AQUI / "erro.log").write_text(traceback.format_exc(), encoding="utf-8")
    raise
