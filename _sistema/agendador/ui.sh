#!/bin/bash
export MSYS_NO_PATHCONV=1
# ui.sh  -> lists visible texts/descs with center coords on the phone
# adb vem com o scrcpy. Com mais de um celular ligado, defina ADB_SERIAL.
AQUI="$(cd "$(dirname "$0")" && (pwd -W 2>/dev/null || pwd))"
DEV=(); [ -n "$ADB_SERIAL" ] && DEV=(-s "$ADB_SERIAL")
adb "${DEV[@]}" shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1
adb "${DEV[@]}" exec-out cat /sdcard/ui.xml > "$AQUI/ui.xml"
UIXML="$AQUI/ui.xml" PYTHONIOENCODING=utf-8 python - <<'PY'
import os, re
x=open(os.environ["UIXML"],encoding="utf-8",errors="ignore").read()
for m in re.finditer(r'<node [^>]*?text="([^"]*)"[^>]*?content-desc="([^"]*)"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',x):
    t,d,a,b,c,e=m.groups()
    if t or d:
        print(f"{(int(a)+int(c))//2},{(int(b)+int(e))//2}  {t!r} {d!r}")
PY
