import json, sys, datetime
base = str(__import__("pathlib").Path(__file__).resolve().parents[2])
conta, arquivo, data, hora = sys.argv[1:5]
obs = sys.argv[5] if len(sys.argv) > 5 else ""
p = base + r"\_sistema\agendamentos.json"
leg = open(base + rf"\Para postar\{conta}\legenda do post.txt", encoding="utf-8").read().strip()
d = json.load(open(p, encoding="utf-8"))
d.append({"conta": conta, "arquivo": arquivo, "data": data, "hora": hora, "legenda": leg, "status": "agendado", "obs": obs,
          "criado_em": datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S-03:00")})
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("ok", len(d))
