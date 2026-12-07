"""Agenda stories da Isa no app Meta Business Suite (celular). Uso: python story_fone.py <mp4> <YYYY-MM-DD> <HH> <MM> [--dialogo]
Começa na Página inicial do app (botão Story em 569,871). Reaproveita fone.py (push, data, hora)."""
import re, sys, time
import fone
from fone import tap, ui, find, sh


def dialogo(data, hh, mm):
    y, mo, dd = map(int, data.split("-"))
    find(lambda t, d: t == "Programar post", tries=3)
    nodes = ui()[1]
    date_node = next(n for n in nodes if n[3] == 952 and n[2] < 540)
    if not (date_node[0] == "Hoje" and data == time.strftime("%Y-%m-%d")):
        tap(date_node[2], date_node[3], 2)
        fone.pick_date(y, mo, dd)
    time_node = next(n for n in ui()[1] if re.fullmatch(r"\d\d:\d\d", n[0]))
    tap(time_node[2], time_node[3], 2)
    tap(411, 713, 0.8); tap(*fone.H[hh], 0.8); tap(669, 713, 0.8); tap(*fone.M[mm], 0.8)
    nodes = ui()[1]
    hv = next(n[0] for n in nodes if (n[2], n[3]) == (411, 713))
    mv = next(n[0] for n in nodes if (n[2], n[3]) == (669, 713))
    if (int(hv), int(mv)) != (hh, mm):
        raise RuntimeError(f"time wrong {hv}:{mv}")
    cx, cy, _ = find(lambda t, d: t == "OK")
    tap(cx, cy, 2)
    shown = [n[0] for n in ui()[1] if re.fullmatch(r"\d\d:\d\d", n[0])]
    if shown != [f"{hh:02d}:{mm:02d}"]:
        raise RuntimeError(f"time shown {shown}")
    cx, cy, _ = find(lambda t, d: t == "PROGRAMAR")
    tap(cx, cy, 2)
    label = next(n[0] for n in ui()[1] if n[0].startswith("Programado para"))
    import datetime
    amanha = (datetime.date.today() + datetime.timedelta(1)).isoformat() == data
    sem = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"][datetime.date(y, mo, dd).weekday()]
    perto = (datetime.date(y, mo, dd) - datetime.date.today()).days < 7
    dia_ok = ("Amanhã" in label) if amanha else (sem in label) if perto and sem in label else (f"{dd} de " in label)
    if f"{hh:02d}:{mm:02d}" not in label or not dia_ok:
        raise RuntimeError("label " + label)
    return label


def confirmar():
    cx, cy, _ = find(lambda t, d: t == "Programar" and d == "Programar")
    tap(cx, cy, 10)
    try:
        cx, cy, _ = find(lambda t, d: t == "Agora não", tries=2, wait=1)
        tap(cx, cy, 1)
    except RuntimeError:
        pass


def agendar(path, data, hh, mm):
    fone.push(path)
    for _ in range(4):
        try:
            cx, cy, _ = find(lambda t, d: t == "Story" and d == "Story", tries=1)
            break
        except RuntimeError:
            sh("input", "keyevent", "4"); time.sleep(2)
    else:
        raise RuntimeError("Página inicial não encontrada")
    tap(cx, cy, 5)
    cx, cy, _ = find(lambda t, d: d.startswith("Selecionar vídeo"))
    tap(cx, cy, 6)
    cx, cy, _ = find(lambda t, d: d == "Avançar")
    tap(cx, cy, 6)
    cx, cy, _ = find(lambda t, d: t == "Programar para mais tarde" or t.startswith("Programado para"))
    tap(cx, cy, 3)
    label = dialogo(data, hh, mm)
    confirmar()
    return label


def cy_ok(d):
    return True


if __name__ == "__main__":
    p, data, hh, mm = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    print(confirmar() if "--confirmar" in sys.argv else agendar(p, data, hh, mm))
