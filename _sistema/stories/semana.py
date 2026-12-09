"""Gera os stories da semana (1 por conta por dia) a partir das fotos escolhidas.

Uso: python _sistema/stories/semana.py AAAA-MM-DD [dias]
Lê Stories/escolha_referencias.json ({conta: [ref, ...]}) e usa Stories/referencias/<ref>.jpg em rodízio.
Saída: Stories/<conta>/story AAAA-MM-DD.mp4 (+ .png), 1080x1920, 15 s, música do momento (as mais novas de Músicas/).
"""
import datetime, json, os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from opcoes import BASE, TEXTOS, render

CONTAS = (json.loads(open(os.path.join(BASE, "_sistema", "contas.json"), encoding="utf-8").read())
          if os.path.exists(os.path.join(BASE, "_sistema", "contas.json")) else {}).get("stories", [])
DUR = 15


def musicas():
    pasta = os.path.join(BASE, "Músicas")
    fs = [os.path.join(pasta, f) for f in os.listdir(pasta) if f.lower().endswith(".mp3")]
    return sorted(fs, key=os.path.getmtime, reverse=True)[:8]


def trecho(musica):
    """Início (s) do trecho de 15 s mais animado (mesma lógica do montar.py)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", musica, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(float)
    if len(a) <= 8000 * 30:
        return 0.0
    rms = np.sqrt(np.convolve(a ** 2, np.ones(8000) / 8000, "valid")[::8000])
    soma = np.convolve(rms, np.ones(DUR), "valid")
    ini, fim = 15, max(16, len(soma) - DUR // 2)
    return float(ini + np.argmax(soma[ini:fim]))


def story(foto, t1, t2, musica, saida):
    png = saida.rsplit(".", 1)[0] + ".png"
    render(foto, t1, t2).save(png)
    ss = trecho(musica)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", png,
                    "-ss", str(ss), "-t", str(DUR), "-i", musica,
                    "-af", f"afade=t=in:d=0.5,afade=t=out:st={DUR - 1}:d=1",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-tune", "stillimage", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-t", str(DUR), "-shortest", "-movflags", "+faststart", saida],
                   check=True)


if __name__ == "__main__":
    inicio = datetime.date.fromisoformat(sys.argv[1])
    dias = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    esc = json.load(open(os.path.join(BASE, "Stories", "escolha_referencias.json"), encoding="utf-8"))
    ms = musicas()
    plano = []
    for k, conta in enumerate(CONTAS):
        refs = esc[conta]
        os.makedirs(os.path.join(BASE, "Stories", conta), exist_ok=True)
        for d in range(dias):
            data = (inicio + datetime.timedelta(d)).isoformat()
            ref = refs[d % len(refs)]
            t1, t2 = TEXTOS[(d + k * 3) % len(TEXTOS)]
            musica = ms[(d + k * 2) % len(ms)]
            saida = os.path.join(BASE, "Stories", conta, f"story {data}.mp4")
            story(os.path.join(BASE, "Stories", "referencias", ref + ".jpg"), t1, t2, musica, saida)
            plano.append({"conta": conta, "data": data, "ref": ref, "texto1": t1, "texto2": t2,
                          "musica": os.path.basename(musica), "arquivo": os.path.relpath(saida, BASE)})
            print(conta, data, ref, os.path.basename(musica), flush=True)
    json.dump(plano, open(os.path.join(BASE, "Stories", "plano_stories.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
