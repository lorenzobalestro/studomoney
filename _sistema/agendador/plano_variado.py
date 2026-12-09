"""Plano de agendamento com horario variado por dia (contas novas, ex.: laraflagrou).

Uso: python plano_variado.py CONTA AAAA-MM-DD DIAS
  8 reels/dia, horario muda a cada dia (madrugada+manha, manha+tarde, tarde+noite...),
  sempre 1h30 a 2h entre posts, inclusive da virada de um dia pro outro.
  Usa a ordem embaralhada do Estudio, pula o que ja esta em _sistema/agendamentos.json e videos > 90 s.
  Escreve plano.json (so com essa conta), igual ao plano.py, para o agendar.py.
"""
import datetime
import json
import os
import random
import re
import subprocess
import sys

BASE = str(__import__("pathlib").Path(__file__).resolve().parents[2])
AQUI = os.path.dirname(os.path.abspath(__file__))
POR_DIA = 8
# inicio do 1o post do dia (minutos), por tipo de dia
JANELAS = [(0, 60), (5 * 60, 7 * 60), (9 * 60, 10 * 60 + 30), (2 * 60, 4 * 60), (7 * 60, 8 * 60 + 30)]

conta, inicio, n_dias = sys.argv[1], datetime.date.fromisoformat(sys.argv[2]), int(sys.argv[3])
os.chdir(BASE)
d = json.load(open("_sistema/estudio/dados.json", encoding="utf-8"))
ag = json.load(open("_sistema/agendamentos.json", encoding="utf-8"))
pf = next(p for p in d["perfis"] if p["nome"] == conta)
usados = {re.sub(r"^\d+\s*-\s*", "", a["arquivo"]) for a in ag if a.get("conta") == conta}
ultimo = max((datetime.datetime.fromisoformat(f"{a['data']}T{a['hora']}") for a in ag if a.get("conta") == conta), default=None)


def dur(p):
    try:
        return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                    capture_output=True, text=True).stdout.strip())
    except Exception:  # noqa: BLE001
        return 0.0


fila = []
pr = pf["prontos"]
for r in d["ordem"][pf["id"]]:
    v = d["videos"].get(r, {})
    if v.get("marca") == "ruim" or v.get("postado") or not os.path.exists(r):
        continue
    sub = r[len(pr) + 1:]
    pasta, nome = sub.rsplit("/", 1) if "/" in sub else ("", sub)
    chave = f"{pasta} {nome}" if pasta else nome
    if chave in usados:
        continue
    fila.append((r, chave))

itens, i, tipo_ant = [], 0, None
for k in range(n_dias):
    dia = inicio + datetime.timedelta(k)
    tipo = random.choice([t for t in range(len(JANELAS)) if t != tipo_ant])
    tipo_ant = tipo
    a, b = JANELAS[tipo]
    t = random.randint(a, b)
    for n in range(POR_DIA):
        if n:
            t += random.randint(90, 120)
        quando = datetime.datetime.combine(dia, datetime.time()) + datetime.timedelta(minutes=t)
        if ultimo and quando - ultimo < datetime.timedelta(minutes=90):
            quando = ultimo + datetime.timedelta(minutes=random.randint(90, 110))
            t = int((quando - datetime.datetime.combine(dia, datetime.time())).total_seconds() // 60)
        if quando.date() != dia:  # passou da meia-noite: para o dia aqui
            break
        while i < len(fila) and dur(fila[i][0]) > 89.5:
            print("pulado (>90s):", fila[i][0])
            i += 1
        if i >= len(fila):
            break
        r, chave = fila[i]
        i += 1
        itens.append({"conta": conta, "data": dia.isoformat(), "hora": quando.strftime("%H:%M"),
                      "path": os.path.abspath(r), "arquivo": f"{n + 1} - {chave}"})
        ultimo = quando
json.dump({conta: itens}, open(os.path.join(AQUI, "plano.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for dia in sorted({x["data"] for x in itens}):
    print(dia, " ".join(x["hora"] for x in itens if x["data"] == dia))
print(conta, "plano", len(itens), "fila", len(fila))
