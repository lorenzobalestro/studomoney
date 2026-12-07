"""Phone helpers for scheduling Isa's reels in the Meta Business Suite Android app.
Usage: python fone.py <local mp4> <YYYY-MM-DD> <HH> <MM>
Prereq: device clipboard holds the caption; app open anywhere (we navigate from the Content > Reels screen)."""
import os, re, subprocess, sys, time

ADB = __import__("shutil").which("adb") or "adb"  # vem com o scrcpy (winget)
DEV = ["-s", os.environ["ADB_SERIAL"]] if os.environ.get("ADB_SERIAL") else []  # vazio = o unico celular ligado
S = str(__import__("pathlib").Path(__file__).resolve().parent)
ENV = {**os.environ, "MSYS_NO_PATHCONV": "1"}


def sh(*a, check=False):
    return subprocess.run([ADB, *DEV, "shell", *a], capture_output=True, text=True, encoding="utf-8", errors="ignore", env=ENV).stdout


def tap(x, y, wait=1.0):
    sh("input", "tap", str(x), str(y))
    time.sleep(wait)


def ui():
    sh("uiautomator", "dump", "/sdcard/ui.xml")
    x = subprocess.run([ADB, *DEV, "exec-out", "cat", "/sdcard/ui.xml"], capture_output=True, env=ENV).stdout.decode("utf-8", "ignore")
    out = []
    for m in re.finditer(r'<node [^>]*?text="([^"]*)"[^>]*?content-desc="([^"]*)"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', x):
        t, d, a, b, c, e = m.groups()
        out.append((t, d, (int(a) + int(c)) // 2, (int(b) + int(e)) // 2))
    return x, out


def find(pred, tries=10, wait=1.5):
    for _ in range(tries):
        x, nodes = ui()
        for t, d, cx, cy in nodes:
            if pred(t, d) and cx > 0:
                return cx, cy, x
        time.sleep(wait)
    raise RuntimeError("not found")


def push(path):
    sh("content", "delete", "--uri", "content://media/external/video/media", "--where", "relative_path='Movies/Isa/'")
    sh("rm", "-f", "/sdcard/Movies/Isa/*.mp4")
    name = f"isa_{int(time.time())}.mp4"
    subprocess.run([ADB, *DEV, "push", path, f"/sdcard/Movies/Isa/{name}"], capture_output=True, env=ENV, check=True)
    sh("am", "broadcast", "-a", "android.intent.action.MEDIA_SCANNER_SCAN_FILE", "-d", f"file:///sdcard/Movies/Isa/{name}")
    time.sleep(2)


H = {0: (540, 1091), 1: (675, 1019), 2: (773, 1118), 3: (810, 1253), 4: (773, 1388), 5: (675, 1486), 6: (540, 1523),
     7: (405, 1486), 8: (306, 1388), 9: (270, 1253), 10: (306, 1118), 11: (405, 1019), 12: (540, 983), 13: (621, 1112),
     14: (680, 1172), 15: (702, 1253), 16: (680, 1334), 17: (621, 1393), 18: (540, 1415), 19: (459, 1393), 20: (399, 1334),
     21: (378, 1253), 22: (399, 1172), 23: (459, 1112)}
M = {0: (540, 983), 5: (675, 1019), 10: (773, 1118), 15: (810, 1253), 20: (773, 1388), 25: (675, 1486), 30: (540, 1523),
     35: (405, 1486), 40: (306, 1388), 45: (270, 1253), 50: (306, 1118), 55: (405, 1019)}
MESES_F = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]


def agendar(path, data, hh, mm):
    push(path)
    # Criar reel
    cx, cy, _ = find(lambda t, d: d == "Criar reel" or t == "Reel")
    tap(cx, cy, 4)
    cx, cy, _ = find(lambda t, d: d.startswith("Criar reel com Vídeo, item 1"))
    tap(cx, cy, 6)
    cx, cy, _ = find(lambda t, d: t == "Avançar" or d == "Avançar", tries=3) if False else (984, 2085, "")
    tap(cx, cy, 6)
    # caption
    cx, cy, _ = find(lambda t, d: t.startswith("Descreva seu reel"))
    tap(cx, cy, 1.5)
    sh("input", "keyevent", "279")
    time.sleep(1.5)
    x, _ = ui()
    if 'Comente "TESTE"' not in x and "Comente &quot;TESTE&quot;" not in x:
        raise RuntimeError("caption not pasted")
    for _ in range(5):  # hide keyboard until the schedule options show
        sh("input", "keyevent", "111")
        time.sleep(1.5)
        try:
            cx, cy, _ = find(lambda t, d: t in ("Programar para mais tarde",) or t.startswith("Programado para"), tries=1)
            break
        except RuntimeError:
            continue
    else:
        raise RuntimeError("schedule options not visible")
    return finalizar(data, hh, mm)


def finalizar(data, hh, mm):
    cx, cy, _ = find(lambda t, d: t in ("Programar para mais tarde",) or t.startswith("Programado para"), tries=2)
    tap(cx, cy, 2)
    # schedule dialog: date then time
    y, mo, dd = map(int, data.split("-"))
    for _t in range(3):
        try:
            cx, cy, x = find(lambda t, d: t == "Programar reel", tries=3)
            break
        except RuntimeError:
            # radio already selected -> dialog does not reopen; toggle via "Postar agora" (only selects the radio)
            ax, ay, _ = find(lambda t, d: t == "Postar agora", tries=2)
            tap(ax, ay, 1)
            bx, by, _ = find(lambda t, d: t in ("Programar para mais tarde",) or t.startswith("Programado para"), tries=2)
            tap(bx, by, 2)
    else:
        raise RuntimeError("schedule dialog did not open")
    nodes = ui()[1]
    date_node = next(n for n in nodes if n[3] == 952 or (n[0] and n[2] < 540 and 900 < n[3] < 1000))
    if not (date_node[0] == "Hoje" and data == time.strftime("%Y-%m-%d")):
        tap(date_node[2], date_node[3], 2)
        pick_date(y, mo, dd)
    time_node = next(n for n in ui()[1] if re.fullmatch(r"\d\d:\d\d", n[0]))
    tap(time_node[2], time_node[3], 2)
    tap(411, 713, 0.8); tap(*H[hh], 0.8); tap(669, 713, 0.8); tap(*M[mm], 0.8)
    nodes = ui()[1]
    hv = next(n[0] for n in nodes if (n[2], n[3]) == (411, 713))
    mv = next(n[0] for n in nodes if (n[2], n[3]) == (669, 713))
    if (int(hv), int(mv)) != (hh, mm):
        raise RuntimeError(f"time wrong {hv}:{mv}")
    cx, cy, _ = find(lambda t, d: t == "OK")
    tap(cx, cy, 2)
    nodes = ui()[1]
    shown = [n[0] for n in nodes if re.fullmatch(r"\d\d:\d\d", n[0])]
    if shown != [f"{hh:02d}:{mm:02d}"]:
        raise RuntimeError(f"time shown {shown}")
    cx, cy, _ = find(lambda t, d: t == "PROGRAMAR")
    tap(cx, cy, 2)
    cx, cy, x = find(lambda t, d: t.startswith("Programado para"))
    label = next(n[0] for n in ui()[1] if n[0].startswith("Programado para"))
    if f"{hh:02d}:{mm:02d}" not in label:
        raise RuntimeError("label " + label)
    cx, cy, _ = find(lambda t, d: t == "Programar reel")
    tap(cx, cy, 10)
    # rating popup
    try:
        cx, cy, _ = find(lambda t, d: t == "Agora não", tries=2, wait=1)
        tap(cx, cy, 1)
    except RuntimeError:
        pass
    return label


def pick_date(y, mo, dd):
    """Date picker (Material): navigate to month, tap day. Prints nodes if it fails."""
    for _ in range(14):
        nodes = ui()[1]
        alvo = [n for n in nodes if n[1] == f"{dd:02d} {MESES_F[mo - 1]} {y}"]
        if alvo:
            tap(alvo[0][2], alvo[0][3], 1); break
        nxt = [n for n in nodes if "próximo" in n[1].lower() or "next" in n[1].lower()]
        if not nxt:
            raise RuntimeError("date picker: " + repr(nodes[:30]))
        tap(nxt[0][2], nxt[0][3], 1)
    ok = [n for n in ui()[1] if n[0] in ("OK", "DEFINIR", "CONCLUÍDO")]
    tap(ok[0][2], ok[0][3], 2)


if __name__ == "__main__":
    p, data, hh, mm = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    print(finalizar(data, hh, mm) if p == "--finish" else agendar(p, data, hh, mm))
