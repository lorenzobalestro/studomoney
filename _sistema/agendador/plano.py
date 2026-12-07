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
HORAS = {
    "juliavallentes": ["08:30", "09:00", "09:30", "10:00", "10:30", "11:00", "11:30", "12:00"],
    "ceciliatestes": ["08:45", "09:15", "09:45", "10:15", "10:45", "11:15", "11:45", "12:15"],
    "isarochatestes": ["08:40", "09:10", "09:40", "10:10", "10:40", "11:10", "11:40", "12:10"],
    "rafalimatestes": ["08:35", "09:05", "09:35", "10:05", "10:35", "11:05", "11:35", "12:05"],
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
