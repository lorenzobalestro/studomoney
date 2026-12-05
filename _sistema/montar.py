"""Monta um video no formato da flavinha:
  intro de 3 s (foto com zoom in/out + legenda) -> recorte da conversa, com musica.

Uso:
  python montar.py --foto FOTO --recorte RECORTE.mp4 --legenda "linha 1|linha 2|linha 3"
                   [--musica original | --musica caminho.mp3 | --musica "nome da musica"]
                   [--saida "6 - Videos prontos/nome.mp4"] [--dur 3]

Musica:
  original  -> usa o som do video original da conversa (mesma musica), alinhado com a conversa
  arquivo   -> caminho de um .mp3/.m4a/.wav (ex.: da pasta Musicas)
  nome      -> qualquer outro texto: baixa o audio do YouTube pelo nome (yt-dlp) para Musicas/
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sis = Path(__file__).parent
base = sis.parent
W, H, FPS = 1080, 1920, 30
def _fonte(nome, reserva="segoeuib.ttf"):
    """Fonte do iPhone (SF Pro) em _sistema/fontes; sem ela, usa a Segoe UI do Windows."""
    f = Path(__file__).parent / "fontes" / nome
    return str(f) if f.exists() else str(Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts" / reserva)


FONTE = _fonte("SF-Pro-Text-Bold.otf")  # fonte do iPhone
EMOJI_DIR = Path(__file__).parent / "fontes" / "emoji"  # emojis da Apple (png), baixados sob demanda


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("erro: " + (r.stderr.strip().splitlines() or ["?"])[-1])
    return r.stdout.strip()


def duracao(p):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))


def emoji_png(ch, tam):
    """Emoji da Apple (emoji-datasource-apple) como imagem; baixa e guarda na primeira vez."""
    cod = "-".join(f"{ord(c):x}" for c in ch if ord(c) != 0xFE0F)
    arq = EMOJI_DIR / f"{cod}.png"
    if not arq.exists():
        EMOJI_DIR.mkdir(parents=True, exist_ok=True)
        subprocess.run(["curl", "-sfL", "-o", str(arq),
                        f"https://cdn.jsdelivr.net/npm/emoji-datasource-apple@15.1.2/img/apple/64/{cod}.png"])
    if not arq.exists():
        return None
    return Image.open(arq).convert("RGBA").resize((tam, tam), Image.LANCZOS)


EMO_RE = r"(?:[🀀-🿿☀-➿⭐❤])️?"


def legenda_png(linhas, destino):
    """Legenda igual a do Instagram no iPhone: SF Pro branca, sombra leve, emojis da Apple."""
    tam = 42
    f_txt = ImageFont.truetype(FONTE, tam)
    t_emo = int(tam * 1.1)
    camada = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d, ds = ImageDraw.Draw(camada), ImageDraw.Draw(sombra)
    alt_linha = int(tam * 1.27)
    y0 = 1371 - alt_linha * (len(linhas) - 1) // 2  # mesmo lugar da legenda da flavinha
    for i, linha in enumerate(linhas):
        pecas = re.findall(EMO_RE + "|(?:(?!" + EMO_RE + ").)+", linha)
        larg = lambda t: t_emo + 4 if re.fullmatch(EMO_RE, t) else d.textlength(t, font=f_txt)
        x = (W - sum(larg(t) for t in pecas)) / 2
        y = y0 + i * alt_linha
        for t in pecas:
            if re.fullmatch(EMO_RE, t):
                e = emoji_png(t, t_emo)
                if e:
                    pos = (int(x + 2), int(y + tam * 0.08))
                    preto = Image.new("RGBA", e.size, (0, 0, 0, 255))
                    preto.putalpha(e.getchannel("A").point(lambda v: v * 0.7))
                    sombra.alpha_composite(preto, (pos[0], pos[1] + 2))  # sombra como a do texto
                    camada.alpha_composite(e, pos)
            else:
                ds.text((x, y + 2), t, font=f_txt, fill=(0, 0, 0, 120))
                d.text((x, y), t, font=f_txt, fill="white", stroke_width=2, stroke_fill=(0, 0, 0, 230))
            x += larg(t)
    sombra = sombra.filter(ImageFilter.GaussianBlur(4))
    Image.alpha_composite(sombra, camada).save(destino)


def quadros_flash(im, dur, pasta):
    """Boomerang com flash da camera frontal: a mao mexe um pouco (zoom/giro/subida) e a tela
    acende iluminando a foto; o trecho vai e volta (boomerang) ate completar a duracao."""
    from PIL import ImageEnhance
    N = 12  # quadros de ida (0,4 s)
    ida = []
    for k in range(N):
        p = k / (N - 1)
        z = 1 + 0.03 * p
        q = im.rotate(-0.8 * p, resample=Image.BICUBIC, center=(im.width / 2, im.height * 0.4))
        cw, ch = im.width / z, im.height / z
        x0, y0 = (im.width - cw) / 2, (im.height - ch) / 2 - 14 * p
        q = q.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((W, H), Image.BICUBIC)
        f = 2.718 ** (-((p - 0.62) / 0.2) ** 2)  # intensidade do flash neste quadro
        if f > 0.02:
            clara = ImageEnhance.Brightness(q).enhance(1 + 0.6 * f)
            clara = ImageEnhance.Contrast(clara).enhance(1 - 0.18 * f)
            clara = ImageEnhance.Color(clara).enhance(1 - 0.3 * f)
            brilho = clara.filter(ImageFilter.GaussianBlur(28))
            q = Image.blend(clara, Image.eval(brilho, lambda v: min(255, int(v * 1.25))), 0.3 * f)
            q = Image.blend(q, Image.new("RGB", q.size, (255, 250, 245)), 0.12 * f)  # luz branca da tela
        ida.append(q)
    ciclo = ida + ida[-2:0:-1]
    total = int(dur * FPS)
    for i in range(total):
        ciclo[i % len(ciclo)].save(pasta / f"q{i:04d}.png")


def intro(foto, linhas, dur, destino, tmp, forca=0.035, efeito="zoom"):
    """Foto preenchendo a tela 9:16 com legenda fixa.
    efeito='zoom': zoom suave entrando e saindo (1 -> 1+forca -> 1).
    efeito='flash': boomerang com flash da camera frontal."""
    im = Image.open(foto).convert("RGB")
    esc = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H))
    leg = tmp / "legenda.png"
    legenda_png(linhas, leg)
    n = int(dur * FPS)
    saida_cod = ["-frames:v", str(n), "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-r", str(FPS), str(destino)]
    if efeito == "flash":
        qd = tmp / "quadros"
        qd.mkdir(exist_ok=True)
        quadros_flash(im.resize((W * 2, H * 2), Image.LANCZOS), dur, qd)
        sh(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(qd / "q%04d.png"), "-i", str(leg),
            "-filter_complex", "[0][1]overlay=0:0,format=yuv420p", *saida_cod])
        return
    base_png = tmp / "foto.png"
    im.resize((W * 2, H * 2), Image.LANCZOS).save(base_png)  # 2x evita tremida no zoom
    zoom = f"1+{forca}*sin(PI*on/{n})"
    sh(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(base_png), "-i", str(leg),
        "-filter_complex",
        f"[0]zoompan=z='{zoom}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},"
        f"format=yuv420p[v];[v][1]overlay=0:0,format=yuv420p", *saida_cod])


FONTE_FIM = _fonte("SF-Pro-Display-Semibold.otf", "seguisb.ttf")


def quadro_fim(quadro, texto, destino):
    """Gancho final igual ao da flavinha: ultimo quadro escurecido, bordas mais escuras e texto grande no meio."""
    import numpy as np
    im = Image.open(quadro).convert("RGB").resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2))
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    dist = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.5) / (H * 0.62)) ** 2)
    vinheta = np.clip(1.0 - dist * 0.75, 0.12, 1.0)[..., None]
    a = a * 0.5 * vinheta
    im = Image.fromarray(a.clip(0, 255).astype("uint8")).convert("RGBA")
    if texto:
        f = ImageFont.truetype(FONTE_FIM, 100)
        d = ImageDraw.Draw(im)
        larg = d.textlength(texto, font=f)
        x, y = (W - larg) / 2, 900
        sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sombra).text((x, y + 3), texto, font=f, fill=(0, 0, 0, 170))
        im.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(5)))
        ImageDraw.Draw(im).text((x, y), texto, font=f, fill="white")
    im.convert("RGB").save(destino)


def original_do_recorte(recorte):
    """Acha o video original (antes do corte) pelo id no fim do nome."""
    i = Path(recorte).stem[-11:]  # id do Instagram tem 11 caracteres (pode ter _)
    for p in (base / "Originais").rglob(f"*_{i}.mp4"):
        return p
    tt = Path(recorte).stem.rsplit("_", 1)[-1]  # id do TikTok: 19 digitos depois do ultimo _
    if tt.isdigit() and len(tt) >= 15:
        for p in (base / "Originais").rglob(f"*_{tt}.mp4"):
            return p
    return None


def piorar(foto, w, h, corte=None):
    """Foto 'sem edicao' para o chat: um pouco escura, apagada, amarelada, levemente mole e com ruido."""
    from PIL import ImageEnhance
    im = Image.open(foto).convert("RGB")
    if corte:  # x0,y0,x1,y1 em pixels da foto: enquadra como foto de chat (mais perto)
        im = im.crop(corte)
    esc = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    im = im.crop((x, y, x + w, y + h))
    im = ImageEnhance.Brightness(im).enhance(0.9)
    im = ImageEnhance.Contrast(im).enhance(0.88)
    im = ImageEnhance.Color(im).enhance(0.85)
    r, g, b = im.split()
    im = Image.merge("RGB", (r.point(lambda v: min(255, v + 6)), g.point(lambda v: min(255, v + 2)), b.point(lambda v: v * 0.93)))
    im = im.resize((w // 2, h // 2), Image.BILINEAR).resize((w, h), Image.BILINEAR)  # perde nitidez
    return Image.blend(im, Image.effect_noise((w, h), 12).convert("RGB"), 0.05)


def mascara_bolha(quadro, area, manter_hora=False):
    """Acha o espaco exato da imagem dentro da bolha verde do WhatsApp num quadro do video.
    area = x0,y0,x1,y1 (um pouco maior que a bolha). A bolha e um retangulo arredondado:
    mede as bordas pela borda verde escura (mediana, para o conteudo da foto nao atrapalhar),
    mede o raio dos cantos e desenha a mascara suavizada. Devolve (mascara L do quadro, caixa)."""
    import numpy as np
    a = np.asarray(Image.open(quadro).convert("RGB")).astype(int)
    x0, y0, x1, y1 = area
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = (g - r > 25) & (g < 120) & (b <= g + 5)

    def fim_trecho(seq):  # indice logo depois do primeiro trecho verde, ou None
        idx = np.flatnonzero(seq)
        if not len(idx):
            return None
        i = idx[0]
        while i < len(seq) and seq[i]:
            i += 1
        return i

    L = {y: fim_trecho(verde[y, x0:x1]) for y in range(y0, y1)}
    R = {y: fim_trecho(verde[y, x0:x1][::-1]) for y in range(y0, y1)}
    ok = [y for y in L if L[y] is not None and R[y] is not None and x0 + L[y] < x1 - R[y]]
    esq = int(np.median([x0 + L[y] for y in ok]))
    dir_ = int(np.median([x1 - R[y] for y in ok]))
    # linhas "da foto": pouco verde entre as bordas (a borda/legenda da bolha e quase toda verde)
    frac = verde[:, esq + 4:dir_ - 4].mean(axis=1)
    meio = (y0 + y1) // 2
    topo = meio
    while topo > y0 and frac[topo - 1] < 0.5:
        topo -= 1
    base_ = meio
    while base_ < y1 and frac[base_] < 0.5:
        base_ += 1

    def raio(linhas, lado):  # ajusta o raio do canto pelo recuo da borda nas primeiras linhas
        melhor, erro_min = 0, 1e9
        for rr in range(2, 60):
            erro = 0
            for dy, y in enumerate(linhas[:rr]):
                if L.get(y) is None:
                    continue
                rec = (x0 + L[y] - esq) if lado == "e" else (dir_ - (x1 - R[y]))
                esperado = rr - (rr ** 2 - (rr - dy - 0.5) ** 2) ** 0.5
                erro += (rec - esperado) ** 2
            erro /= rr
            if erro < erro_min:
                melhor, erro_min = rr, erro
        return melhor

    r_topo = round((raio(list(range(topo, topo + 60)), "e") + raio(list(range(topo, topo + 60)), "d")) / 2)
    r_base = round((raio(list(range(base_ - 1, base_ - 61, -1)), "e") + raio(list(range(base_ - 1, base_ - 61, -1)), "d")) / 2)
    caixa = (esq, topo, dir_, base_)
    S = 4  # desenha em 4x e reduz: canto liso
    w, h = (dir_ - esq) * S, (base_ - topo) * S
    m = Image.new("L", (w, h), 0)
    dm = ImageDraw.Draw(m)
    dm.rounded_rectangle([0, 0, w - 1, h - 1], radius=max(1, r_topo * S), fill=255)
    m2 = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m2).rounded_rectangle([0, 0, w - 1, h - 1], radius=max(1, r_base * S), fill=255)
    m.paste(m2.crop((0, h // 2, w, h)), (0, h // 2))
    m = m.resize((dir_ - esq, base_ - topo), Image.LANCZOS)
    mask = Image.new("L", (a.shape[1], a.shape[0]), 0)
    mask.paste(m, (esq, topo))
    hora = None
    if manter_hora:  # foto sem legenda: a hora "19:48 vv" fica escrita em cima da foto, no canto.
        # Tira so as letras brancas do original (mais claras que o fundo em volta) e repoe por cima.
        zx0, zy0 = dir_ - int((dir_ - esq) * 0.34), base_ - 80
        reg = Image.open(quadro).convert("L").crop((zx0, zy0, dir_, base_))
        fundo = reg.filter(ImageFilter.MedianFilter(21))
        dif = np.asarray(reg).astype(int) - np.asarray(fundo).astype(int)
        alfa = np.clip((dif - 15) * 3, 0, 255).astype("uint8")
        hora = Image.new("RGBA", (a.shape[1], a.shape[0]), (0, 0, 0, 0))
        camada = Image.new("RGBA", reg.size, (255, 255, 255, 0))
        camada.putalpha(Image.fromarray(alfa))
        hora.paste(camada, (zx0, zy0))
    print(f"   bolha: {caixa} raio {r_topo}/{r_base}", flush=True)
    return mask, caixa, hora


def melhor_trecho(arquivo, dur):
    """Segundo onde comeca o trecho mais animado (mais alto) da musica, pulando a introducao."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(arquivo), "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(float)
    if len(a) < 8000 * 30:
        return 0.0
    rms = np.sqrt(np.convolve(a ** 2, np.ones(8000) / 8000, "valid")[::8000])  # volume por segundo
    jan = int(min(dur, 25))
    soma = np.convolve(rms, np.ones(jan), "valid")
    ini = 15  # pula a introducao
    fim = max(ini + 1, len(soma) - int(dur) // 2)
    return float(ini + np.argmax(soma[ini:fim])) if fim > ini else 0.0


def musica_por_nome(nome):
    pasta = base / "Músicas"
    pasta.mkdir(exist_ok=True)
    seguro = re.sub(r'[\\/:*?"<>|]', "", nome).strip()
    achado = list(pasta.glob(f"{seguro}.*"))
    if achado:
        return achado[0]
    sh([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "-x", "--audio-format", "mp3",
        "-o", str(pasta / f"{seguro}.%(ext)s"), f"ytsearch1:{nome}"])
    return next(pasta.glob(f"{seguro}.*"))


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--foto", required=True)
    a.add_argument("--recorte", required=True)
    a.add_argument("--legenda", default="")
    a.add_argument("--musica", default="original")
    a.add_argument("--musica-inicio", type=float, default=-1, help="segundo da musica para comecar (-1 = trecho mais animado)")
    a.add_argument("--saida")
    a.add_argument("--dur", type=float, default=3.0)
    a.add_argument("--efeito", default="zoom", choices=["zoom", "flash"], help="efeito da intro")
    a.add_argument("--fim", default="Leia a legenda", help="texto do gancho final (vazio = sem gancho)")
    a.add_argument("--fim-dur", type=float, default=1.2, help="segundos do gancho final")
    a.add_argument("--zoom", type=float, default=0.035, help="forca do zoom in/out da intro (0.035 = 3,5%%)")
    a.add_argument("--chat-foto", help="foto que substitui a imagem mandada na conversa")
    a.add_argument("--chat-area", default="330,385,1060,1365", help="x0,y0,x1,y1 em volta da bolha com a imagem")
    a.add_argument("--chat-quadro", type=float, default=1.0, help="segundo do recorte usado para medir a bolha")
    a.add_argument("--chat-corte", help="x0,y0,x1,y1: parte da foto que aparece no chat")
    a.add_argument("--chat-de", type=float, default=0.0, help="segundo do recorte em que a imagem aparece")
    a.add_argument("--chat-ate", type=float, default=2.15, help="segundo do recorte em que a imagem some")
    a.add_argument("--chat-hora", action="store_true", help="mantem a hora escrita em cima da foto (foto sem legenda)")
    o = a.parse_args()

    recorte = Path(o.recorte)
    saida = Path(o.saida) if o.saida else base / "6 - Videos prontos" / f"{Path(o.foto).stem}__{recorte.stem}.mp4"
    saida.parent.mkdir(parents=True, exist_ok=True)
    linhas = [l.strip() for l in o.legenda.split("|") if l.strip()]

    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        print("1/3 intro...", flush=True)
        intro(o.foto, linhas, o.dur, tmp / "intro.mp4", tmp, o.zoom, o.efeito)
        troca = ""
        entradas = []
        if o.chat_foto:
            sh(["ffmpeg", "-v", "error", "-y", "-ss", str(o.chat_quadro), "-i", str(recorte), "-frames:v", "1", str(tmp / "q.png")])
            mask, (cx0, cy0, cx1, cy1), hora = mascara_bolha(tmp / "q.png", tuple(int(v) for v in o.chat_area.split(",")), o.chat_hora)
            corte = tuple(int(v) for v in o.chat_corte.split(",")) if o.chat_corte else None
            foto = piorar(o.chat_foto, cx1 - cx0, cy1 - cy0, corte=corte)
            camada = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            camada.paste(foto, (cx0, cy0))
            camada.putalpha(mask)
            if hora:
                camada.alpha_composite(hora)
            camada.save(tmp / "chat.png")
            entradas = ["-i", str(tmp / "chat.png")]
            troca = f"[b0][3]overlay=0:0:enable='between(t,{o.chat_de},{o.chat_ate})'[b];"
        print("2/3 juntando com a conversa...", flush=True)
        dur_rec = duracao(recorte)
        fim_dur = o.fim_dur if o.fim else 0.0
        if o.fim:
            sh(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.3", "-i", str(recorte), "-update", "1", "-frames:v", "1", str(tmp / "ultimo.png")])
            quadro_fim(tmp / "ultimo.png", o.fim, tmp / "fim.png")
            sh(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(tmp / "fim.png"), "-t", f"{fim_dur:.3f}", "-r", str(FPS),
                "-vf", "format=yuv420p,setsar=1", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", str(tmp / "fim.mp4")])
        total = o.dur + dur_rec + fim_dur
        # audio: escolhe a fonte e o ponto de inicio
        if o.musica == "original":
            orig = original_do_recorte(recorte)
            if orig:
                corte = duracao(orig) - duracao(recorte)       # onde a conversa comeca no original
                fonte, inicio = orig, max(0.0, corte - o.dur)   # musica bate com a conversa igual ao original
            else:
                fonte, inicio = recorte, 0.0
        elif Path(o.musica).exists():
            fonte = Path(o.musica)
            inicio = o.musica_inicio if o.musica_inicio >= 0 else melhor_trecho(fonte, total)
        else:
            print("   baixando musica:", o.musica, flush=True)
            fonte = musica_por_nome(o.musica)
            inicio = o.musica_inicio if o.musica_inicio >= 0 else melhor_trecho(fonte, total)
        print(f"3/3 audio: {Path(fonte).name} (a partir de {inicio:.0f}s)", flush=True)
        sh(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "intro.mp4"), "-i", str(recorte),
            "-ss", f"{inicio:.3f}", "-i", str(fonte), *entradas, *(["-i", str(tmp / "fim.mp4")] if o.fim else []),
            "-filter_complex",
            f"[0:v]setsar=1[a];[1:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,"
            f"fps={FPS},setsar=1[{'b0' if troca else 'b'}];{troca}"
            + (f"[{4 if troca else 3}:v]setsar=1[c];[a][b][c]concat=n=3:v=1:a=0[v];" if o.fim else "[a][b]concat=n=2:v=1:a=0[v];") +
            f"[2:a]atrim=0:{total:.3f},afade=t=out:st={max(0, total - 1.5):.3f}:d=1.5[m]",
            "-map", "[v]", "-map", "[m]", "-t", f"{total:.3f}",
            "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart", str(saida)])
    print("pronto:", saida)


if __name__ == "__main__":
    main()
