"""Exclui o story programado de um dia no Planner do app (celular). Uso: python story_del.py D [--explorar]"""
import re, sys, time
import fone
from fone import tap, ui, sh

def achar(dd):
    alvo = f"15 s\n{dd} de dezembro de 2026 às 08:00"
    x, nodes = ui()
    dia = [n for n in nodes if n[0] == str(dd) and n[3] == 601]
    if dia:
        tap(dia[0][2], dia[0][3], 2.5)
        sh("input", "swipe", "540", "900", "540", "1300", "300"); time.sleep(1.2)
    for i in range(12):
        x, nodes = ui()
        sts = [n for n in nodes if n[1] == "Mostre as ações do story disponíveis"]
        tx = [n for n in nodes if n[0].endswith(f"15 s\n{dd} de dezembro de 2026 às 08:00") or n[0].endswith(f"15 s&#10;{dd} de dezembro de 2026 às 08:00")]
        if tx:
            b = min(sts, key=lambda n: abs(n[3] - tx[0][3]))
            return b if 300 < b[3] < 2050 else (_ for _ in ()).throw(RuntimeError("fora da tela"))
        sh("input", "swipe", "540", "900", "540", "1700", "300") if i < 6 else sh("input", "swipe", "540", "1700", "540", "900", "300")
        time.sleep(1.2)
    raise RuntimeError("story nao achado")

dd = int(sys.argv[1])
b = achar(dd)
tap(b[2], b[3], 2)
nodes = ui()[1]
if "--explorar" in sys.argv:
    print([n for n in nodes if n[0] or n[1]][:40]); sys.exit()
cx, cy, _ = fone.find(lambda t, d: t == "Excluir story")
tap(cx, cy, 2)
cx, cy, _ = fone.find(lambda t, d: t == "Excluir")
tap(cx, cy, 3)
print("excluido", dd)
