"""Controle do celular (Android no USB) pelo Claude, via adb.

Uso:
  python celular.py tela [nome]          print da tela -> _sistema/ferramentas/celular_tela/<nome>.png (reduzido p/ ler)
  python celular.py toque X Y            toca no ponto (coordenadas da tela REAL do celular)
  python celular.py arrastar X1 Y1 X2 Y2 [ms]
  python celular.py texto "oi tudo bem"  digita (sem acentos: limitacao do adb)
  python celular.py tecla voltar|inicio|enter|apps
  python celular.py enviar ARQUIVO       manda um arquivo pra galeria do celular (/sdcard/Pictures)
  python celular.py abrir com.whatsapp   abre um app pelo pacote
  python celular.py tamanho              resolucao real da tela

O print sai reduzido pela metade: multiplique as coordenadas lidas no print por ESCALA (2) antes de tocar.
"""
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "estudio"))
import celular as cel  # noqa: E402

ESCALA = 2
PASTA = Path(__file__).resolve().parent / "celular_tela"
TECLAS = {"voltar": "KEYCODE_BACK", "inicio": "KEYCODE_HOME", "enter": "KEYCODE_ENTER", "apps": "KEYCODE_APP_SWITCH"}


def adb(*a, saida=False):
    exe = cel.adb()
    if not exe:
        sys.exit("adb nao encontrado: rode instalar.ps1 (instala o scrcpy, que traz o adb)")
    r = subprocess.run([exe, *a], capture_output=True)
    if r.returncode:
        sys.exit(r.stderr.decode("utf-8", "replace").strip() or "erro no adb")
    return r.stdout if saida else None


def tela(nome="tela"):
    from PIL import Image
    PASTA.mkdir(exist_ok=True)
    png = PASTA / f"{nome}_full.png"
    png.write_bytes(adb("exec-out", "screencap", "-p", saida=True))
    im = Image.open(png)
    pequeno = PASTA / f"{nome}.png"
    im.resize((im.width // ESCALA, im.height // ESCALA)).save(pequeno)
    print(pequeno, f"(real {im.width}x{im.height}, multiplique por {ESCALA})")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    c, a = sys.argv[1], sys.argv[2:]
    if c == "tela":
        tela(*(a[:1] or ["tela"]))
    elif c == "toque":
        adb("shell", "input", "tap", a[0], a[1])
    elif c == "arrastar":
        adb("shell", "input", "swipe", *a[:4], a[4] if len(a) > 4 else "300")
    elif c == "texto":
        adb("shell", "input", "text", " ".join(a).replace(" ", "%s"))
    elif c == "tecla":
        adb("shell", "input", "keyevent", TECLAS.get(a[0], a[0]))
    elif c == "enviar":
        f = Path(a[0]).resolve()
        dest = f"/sdcard/Pictures/{f.name}"
        adb("push", str(f), dest)
        adb("shell", "am", "broadcast", "-a", "android.intent.action.MEDIA_SCANNER_SCAN_FILE", "-d", f"file://{dest}")
        print(dest)
    elif c == "abrir":
        adb("shell", "monkey", "-p", a[0], "-c", "android.intent.category.LAUNCHER", "1")
    elif c == "tamanho":
        print(adb("shell", "wm", "size", saida=True).decode().strip())
    else:
        sys.exit(__doc__)
    if c in ("toque", "arrastar", "tecla", "abrir"):
        time.sleep(1.5)


if __name__ == "__main__":
    os.environ.setdefault("MSYS_NO_PATHCONV", "1")
    main()
