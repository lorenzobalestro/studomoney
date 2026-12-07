"""Agenda no celular (app Meta Business Suite, logado na conta) os itens de plano.json de uma conta.
Uso: python celular.py isarochatestes [limite]
Pula itens já registrados em agendamentos.json (mesma conta+data+hora). Para no primeiro erro.
A legenda vem da área de transferência do celular (sincronizada pelo scrcpy): antes de rodar, copie a legenda no PC
e cole uma vez na janela do scrcpy (Ctrl+V) para o celular recebê-la."""
import json, subprocess, sys, os, time
S = os.path.dirname(os.path.abspath(__file__))
AG = str(__import__("pathlib").Path(__file__).resolve().parent.parent / "agendamentos.json")
sys.path.insert(0, S)
import fone
conta = sys.argv[1]
plano = json.load(open(os.path.join(S, "plano.json"), encoding="utf-8")).get(conta, [])
limite = int(sys.argv[2]) if len(sys.argv) > 2 else len(plano)
feitos = 0
for it in plano:
    ag = json.load(open(AG, encoding="utf-8"))
    if any(a["conta"] == it["conta"] and a["data"] == it["data"] and a["hora"] == it["hora"] for a in ag):
        continue
    hh, mm = map(int, it["hora"].split(":"))
    try:
        label = fone.agendar(it["path"], it["data"], hh, mm)
    except Exception as e:
        print("retry finalizar after", repr(e), flush=True)
        time.sleep(5)
        label = fone.finalizar(it["data"], hh, mm)
    print(it["data"], it["hora"], label, flush=True)
    subprocess.run([sys.executable, os.path.join(S, "log2.py"), it["conta"], it["arquivo"], it["data"], it["hora"]], check=True)
    feitos += 1
    if feitos >= limite:
        break
print("feitos", feitos)
