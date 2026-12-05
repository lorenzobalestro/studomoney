"""Lote: 10 conversas da flavinha x 3 capas = 30 videos em '6 - Videos prontos/<capa>/'.
Fotos que ja aparecem nas conversas ficam como estao (sem --chat-foto)."""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sis = Path(__file__).resolve().parent.parent  # _sistema (scripts ficam em _sistema/ferramentas)
base = sis.parent
REC = base / "1 - Recortes flavinha"

CAPAS = [
    ("capa cabelo", "Fotos capas/capa_01.webp"),
    ("capa corpo", "Fotos capas/capa_02.webp"),
    ("capa beijo", "Fotos capas/capa_03.webp"),
]

# conversa -> 3 legendas (uma por capa)
CONVERSAS = {
    "002": ["Testei o marido de uma cliente ✨|Fingi que mandei msg errado|(ela pediu o teste) kkk",
            "A esposa me pediu pra testar|Disse que errei o número|(em 10 min ele caiu) 💔",
            "Testei a fidelidade ✨✨|De um marido 'fiel', a pedido|da esposa (olha no que deu) 👀"],
    "003": ["Testei a fidelidade|De um marido, que não sai|C esposa ✨",
            "Testei a fidelidade ✨|Do namorado da minha prima|Fingi querer comprar o iPhone dele 😳",
            "Fingi interesse no iPhone|Que ele tava vendendo ✨|(ele queria vender outra coisa) kkk"],
    "004": ["Ela achava que ele jamais|Cairia, até eu fazer o teste|(Olha reação dele)",
            "Testei o noivo de uma seguidora ✨|Ela jurava que ele era fiel|(olha a reação dele) 👀",
            "Testei a fidelidade ✨|Do Felipe, namorado da amiga|(ele não esperava por essa) 😳"],
    "009": ["Testei a fidelidade ✨✨|De um personal casado, há|8 anos, (dizia ser fiel) kkk",
            "Pedi dica de treino pro|Personal casado ✨|(ele quis treinar outra coisa) 😳",
            "Testei um personal casado ✨|A pedido da esposa dele|(olha no que deu) 👀"],
    "014": ["Testei o noivo da minha amiga ✨|Mandei 'oii pedro' por engano|(olha no que deu) 👀",
            "Mandei msg pro número errado|De propósito ✨|(ele tem namorada) kkk",
            "Fingi que errei o número ✨|Ele disse que era solteiro|(a namorada do lado) 💔"],
    "017": ["Testei um noivo que casa|Semana que vem ✨|(olha o que ele respondeu) 😳",
            "Ele vai casar semana que vem|E pediu minha foto ✨|(a noiva me pediu o teste) 💔",
            "Testei a fidelidade ✨|De um noivo, 7 dias antes|Do casamento (dizia ser fiel) kkk"],
    "018": ["Testei o líder da igreja ✨|Casado e 'temente a Deus'|(olha no que deu) 👀",
            "Pedi conselho pro irmão|Da igreja ✨|(ele queria me 'aconselhar' fora) 😳",
            "Testei a fidelidade ✨|De um casado da igreja|(ele jurava ser fiel) kkk"],
    "021": ["Testei a fidelidade ✨|Do namorado de uma seguidora|(dizia ser fiel) kkk",
            "Ele me viu uma vez na recepção|E pediu foto na hora ✨|(ele namora há 3 anos) 💔",
            "Testei o namorado da|Minha colega de trabalho ✨|(olha a reação dele) 👀"],
    "024": ["Testei o cabeleireiro casado ✨|Fingi que queria pintar de loiro|(disse que era solteiro) 😳",
            "Testei a fidelidade ✨|Do cabeleireiro da minha tia|(casado há 5 anos) kkk",
            "Marquei horário no cabeleireiro|Casado da minha amiga ✨|(olha no que deu) 👀"],
    "032": ["Testei o namorado da minha amiga ✨|Fingi querer comprar o ingresso|(me chamou pro camarote) 😳",
            "Fui comprar o ingresso dele ✨|E ganhei convite pro camarote|(a namorada não ia) 💔",
            "Testei a fidelidade ✨|Do namorado tatuado da|Minha prima (olha no que deu) 👀"],
}

MUSICAS = [
    "Tubarão Te Amo DJ LK MC Ryan SP",
    "Pedro Sampaio MC Meno K Melody Jetski",
    "Henrique e Juliano Liberdade Provisória",
    "Simone Mendes Erro Gostoso",
    "Lembrei de Tu MC Meno K Oruam",
    "Ana Castela Pipoco",
    "Pedro Sampaio Dançarina",
    "MC Kevin o Chris Tipo Gin",
    "Zé Felipe Malvadão 3",
    "Léo Santana Melody Desliza",
]


def tarefas():
    for c, (pasta, foto) in enumerate(CAPAS):
        for r, (num, legendas) in enumerate(CONVERSAS.items()):
            rec = next(REC.glob(f"{num}_*.mp4"))
            musica = MUSICAS[(r + c * 3) % len(MUSICAS)]
            saida = base / "6 - Videos prontos" / pasta / f"{r + 1:02d}_{num}.mp4"
            yield [sys.executable, str(sis / "montar.py"), "--foto", foto, "--recorte", str(rec),
                   "--legenda", legendas[c], "--musica", musica, "--saida", str(saida)], saida


def rodar(t):
    cmd, saida = t
    if saida.exists():
        return f"ja existe {saida.name}"
    saida.parent.mkdir(parents=True, exist_ok=True)
    p = subprocess.run(cmd, cwd=base, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return f"{'ok' if p.returncode == 0 else 'ERRO'} {saida.parent.name}/{saida.name}" + ("" if p.returncode == 0 else "\n" + p.stderr[-800:])


if __name__ == "__main__":
    sys.path.insert(0, str(sis))
    import montar
    for m in MUSICAS:  # baixa antes, uma de cada vez
        print("musica:", montar.musica_por_nome(m).name, flush=True)
    with ThreadPoolExecutor(3) as ex:
        for res in ex.map(rodar, list(tarefas())):
            print(res, flush=True)
