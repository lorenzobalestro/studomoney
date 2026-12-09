"""Monta o plano de agendamento: 8 reels/dia/conta a partir da ordem embaralhada do Estúdio.

Uso: python plano.py AAAA-MM-DD [dias]
  Gera plano.json (nesta pasta) com {conta: [{conta, data, hora, path, arquivo}]} para `dias` dias a partir da data.
  Pula vídeos já postados, marcados "ruim" ou já presentes em _sistema/agendamentos.json.
  Quando a fila de uma conta acaba (todas as combinações capa × conversa já usadas), recomeça o ciclo:
  reposta os vídeos, sempre os que foram agendados há mais tempo primeiro, em ordem embaralhada.
  Vídeos com mais de 90 s são pulados (o Business Suite recusa).
"""
import json, os, re, sys, datetime, random, subprocess

BASE = str(__import__("pathlib").Path(__file__).resolve().parents[2])
AQUI = os.path.dirname(os.path.abspath(__file__))
HORAS = {  # 2h+ entre posts, espalhado no dia (regra de 2026-12-07)
    "juliavallentes": ["01:20", "05:50", "08:20", "10:50", "13:20", "15:50", "18:50", "21:20"],
    "ceciliatestes": ["01:55", "06:25", "08:55", "11:25", "13:55", "16:25", "19:25", "21:55"],
    "isarochatestes": ["00:12", "06:42", "09:12", "11:42", "14:12", "16:42", "19:42", "22:12"],
    "rafalimatestes": ["00:48", "05:18", "07:48", "10:18", "12:48", "15:18", "18:18", "20:48"],
    # contas novas: madrugada+manha, 1h30-2h (regra de 2026-12-08)
    "livia.investiga": ["00:00", "02:00", "04:00", "06:00", "07:30", "09:00", "10:30", "12:00"],
    "carolcasosreais": ["00:15", "02:15", "04:15", "06:15", "07:45", "09:15", "10:45", "12:15"],
    "laraflagrou": ["00:30", "02:30", "04:30", "06:30", "08:00", "09:30", "11:00", "12:30"],
}

inicio = datetime.date.fromisoformat(sys.argv[1])
n_dias = int(sys.argv[2]) if len(sys.argv) > 2 else 1
DIAS = [(inicio + datetime.timedelta(i)).isoformat() for i in range(n_dias)]

_dur = {}
def duracao(p):
    if p not in _dur:
        try:
            _dur[p] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                           capture_output=True, text=True).stdout.strip())
        except Exception:
            _dur[p] = 0.0
    return _dur[p]

os.chdir(BASE)
d = json.load(open("_sistema/estudio/dados.json", encoding="utf-8"))
ag = json.load(open("_sistema/agendamentos.json", encoding="utf-8"))
plano = {}
for pf in d["perfis"]:
    conta, pr = pf["nome"], pf["prontos"]
    if conta not in HORAS:
        continue
    ja_tem = {(a["data"], a["hora"]) for a in ag if a.get("conta") == conta}
    usados = {re.sub(r"^\d+\s*-\s*", "", a["arquivo"]) for a in ag if a.get("conta") == conta}
    todos = []
    for r in d["ordem"][pf["id"]]:
        v = d["videos"].get(r, {})
        if v.get("marca") == "ruim" or not os.path.exists(r):
            continue
        if duracao(r) > 89.5:  # Business Suite recusa reel com mais de 90 s
            print("pulado (>90s):", r)
            continue
        sub = r[len(pr) + 1:]
        pasta, nome = sub.rsplit("/", 1) if "/" in sub else ("", sub)
        todos.append((r, f"{pasta} {nome}" if pasta else nome, v.get("postado")))
    fila = [(r, c) for r, c, post in todos if not post and c not in usados]
    if len(fila) < len(DIAS) * len(HORAS[conta]):
        # ciclo completo: completa com repostagens, sempre os vídeos usados há mais tempo primeiro (ordem embaralhada no empate)
        ultimo = {}
        for a in ag:
            if a.get("conta") == conta:
                c = re.sub(r"^\d+\s*-\s*", "", a["arquivo"])
                ultimo[c] = max(ultimo.get(c, ""), a["data"] + a["hora"])
        na_fila = {c for _, c in fila}
        resto = [(r, c) for r, c, _ in todos if c not in na_fila]
        random.shuffle(resto)
        resto.sort(key=lambda rc: ultimo.get(rc[1], ""))
        fila += resto
        print(conta, "ciclo completo: repostando", len(resto), "vídeos na ordem do mais antigo")
    itens, i = [], 0
    for dia in DIAS:
        for n, h in enumerate(HORAS[conta]):
            if (dia, h) in ja_tem:
                continue
            if i >= len(fila):
                break
            r, chave = fila[i]; i += 1
            itens.append({"conta": conta, "data": dia, "hora": h, "path": os.path.abspath(r), "arquivo": f"{n + 1} - {chave}"})
    plano[conta] = itens
    print(conta, "fila", len(fila), "plano", len(itens))
json.dump(plano, open(os.path.join(AQUI, "plano.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
