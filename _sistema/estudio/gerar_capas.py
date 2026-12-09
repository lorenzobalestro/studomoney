"""Gera as capas de uma modelo a partir de uma foto de referência, dividindo as cenas entre Gemini e ChatGPT.

Uso: python gerar_capas.py <referencia.jpg> <pasta Fotos capas> <status.json>
     python gerar_capas.py --login            (abre o Chrome com Gemini e ChatGPT pra logar uma vez)

Cenas em estilos_capas.json: cenas ímpares no Gemini, pares no ChatGPT, as duas abas ao mesmo tempo.
Usa um Chrome só pra isso em %LOCALAPPDATA%/FIDEStu/gemini (logins ficam salvos).
"""
import asyncio, json, os, sys, time
from pathlib import Path
from playwright.async_api import async_playwright

PERFIL = Path(os.environ["LOCALAPPDATA"]) / "FIDEStu" / "gemini"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
ESTILOS = Path(__file__).with_name("estilos_capas.json")
GEMINI, GPT = "https://gemini.google.com/app", "https://chatgpt.com/"
BAIXAR = "button[aria-label='Baixar imagem no tamanho original']"
GPT_IMG = "[data-message-author-role=assistant] img, article img[alt]"
GPT_GERADA = "img[alt*='gerada' i], img[alt*='generated' i], img[alt*='criada' i]"  # imagem que o ChatGPT gerou (fica fora da mensagem)
GPT_CAIXA = "#prompt-textarea, div.ProseMirror[contenteditable=true]"  # o ChatGPT trocou a textarea por um ProseMirror
RECUSA = ("não posso", "nao posso", "não consigo", "não é possível", "não tenho essas", "não posso te ajudar",
          "i can't", "i cannot", "i'm unable", "unable to", "violat", "diretrizes", "políticas", "policy")
RECUSADAS = []  # capas que a IA se negou a fazer (o app mostra)


def recusou(txt):
    t = (txt or "").lower()
    return any(x in t for x in RECUSA)


def reserva(prompt):
    """Versão mais neutra da cena, pra segunda tentativa quando a IA recusa."""
    e = json.loads(ESTILOS.read_text(encoding="utf-8"))
    cena = prompt.split("Cena:", 1)[-1].strip()
    return f"{e.get('reserva', e['base'])} {cena}"


def pedidos():
    """Lista de (tag, prompt, motor). Cena 1 Gemini, cena 2 GPT, cena 3 Gemini..."""
    e = json.loads(ESTILOS.read_text(encoding="utf-8"))
    out = []
    for n, cena in enumerate(e["cenas"], 1):
        motor = "gemini" if n % 2 else "gpt"
        if isinstance(cena, dict):  # cena com texto completo e, se tiver, foto de referência
            foto = str(ESTILOS.parent / cena["foto"]) if cena.get("foto") else None
            out.append((f"{n:02d}a", cena["texto"], motor, foto))
            continue
        out.append((f"{n:02d}a", f"{e['base']} Cena: {cena}", motor, None))
        if e.get("por_cena", 1) > 1:
            out.append((f"{n:02d}b", e["segunda"], motor, None))
    return out


async def abrir(p, visivel):
    PERFIL.mkdir(parents=True, exist_ok=True)
    args = ["--disable-blink-features=AutomationControlled", "--no-first-run", "--no-default-browser-check"]
    if not visivel:
        args.append("--window-position=-2400,0")
    return await p.chromium.launch_persistent_context(str(PERFIL), executable_path=CHROME, headless=False,
                                                      locale="pt-BR", accept_downloads=True, args=args)


async def login():
    async with async_playwright() as p:
        ctx = await abrir(p, True)
        await ctx.pages[0].goto(GEMINI)
        await (await ctx.new_page()).goto(GPT)
        while ctx.pages:  # espera a pessoa fechar a janela
            await asyncio.sleep(1)


async def escrever(pg, sel, texto):
    caixa = pg.locator(sel).first
    await caixa.click()
    await caixa.type(texto, delay=5)
    await pg.keyboard.press("Enter")


MOTOR = {}  # nome -> o que está fazendo (vai pro status que o app mostra)
AVISAR = [lambda: None]


def fase(nome, txt):
    MOTOR[nome] = txt
    AVISAR[0]()


def celular(im):
    """Tira o 'brilho de IA': menos nitidez e saturação, grão de câmera de celular, tamanho de foto de stories."""
    from PIL import Image, ImageEnhance, ImageFilter
    w, h = im.size
    if w > 1080:
        im = im.resize((1080, round(h * 1080 / w)))
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    im = ImageEnhance.Color(im).enhance(0.9)
    im = ImageEnhance.Contrast(im).enhance(0.95)
    ruido = Image.effect_noise(im.size, 18).convert("RGB")
    im = Image.blend(im, ruido, 0.035)
    return im


class Recusa(Exception):
    pass


class Login(Exception):
    pass


class Limite(Exception):
    pass


async def subir_foto(pg, ref):
    fotos = [str(x) for x in ref] if isinstance(ref, (list, tuple)) else [str(ref)]
    await pg.locator("input[type=file]").first.set_input_files(fotos)
    await pg.wait_for_timeout(5000)


async def gemini_uma(pg, ref, prompt, tmp):
    """Uma capa no Gemini, sempre numa conversa nova com a foto da modelo."""
    await pg.goto(GEMINI); await pg.wait_for_timeout(7000)
    if "accounts.google.com" in pg.url or not await pg.locator("[contenteditable=true]").count():
        raise Login("Gemini")
    await subir_foto(pg, ref)
    await escrever(pg, "[contenteditable=true]", prompt)
    fim = time.time() + 240
    while time.time() < fim:
        await pg.wait_for_timeout(3000)
        if await pg.locator(BAIXAR).count():
            break
        resp = pg.locator("model-response")
        if await resp.count():
            t = (await resp.last.inner_text()).lower()
            if recusou(t):
                raise Recusa()
            if "limite" in t and ("imag" in t or "hoje" in t):
                raise Limite("Gemini bateu o limite de imagens")
    else:
        raise RuntimeError("Gemini demorou demais")
    await pg.wait_for_timeout(2500)
    try:
        async with pg.expect_download(timeout=60000) as dl:
            await pg.locator(BAIXAR).last.click(force=True)
        return (await dl.value).path()
    except Exception:  # noqa: BLE001  botão não soltou o arquivo: pega a imagem direto da resposta
        img = pg.locator("model-response img").last
        await baixar_img(pg, img, await img.get_attribute("src") or "", tmp)
        return tmp


async def gpt_uma(pg, ref, prompt, tmp):
    """Uma capa no ChatGPT, sempre num chat novo com a foto da modelo."""
    await pg.goto(GPT); await pg.wait_for_timeout(7000)
    if not await pg.locator(GPT_CAIXA).count() or await pg.get_by_role("button", name="Entrar").count():
        raise Login("ChatGPT")
    await subir_foto(pg, ref)
    await escrever(pg, GPT_CAIXA, prompt)
    fim, ultimo, estavel = time.time() + 300, "", 0
    while time.time() < fim:
        await pg.wait_for_timeout(4000)
        imgs = pg.locator(GPT_GERADA)
        n = await imgs.count()
        if n:
            src = await imgs.nth(n - 1).get_attribute("src") or ""
            estavel = estavel + 1 if src and src == ultimo else 0
            ultimo = src
            if estavel >= 3:  # a imagem parou de mudar (terminou de gerar)
                break
        else:
            msg = pg.locator("[data-message-author-role=assistant]")
            t = (await msg.last.inner_text()).lower() if await msg.count() else ""
            txt = (await pg.locator("main").inner_text())[-500:].lower()
            if "limite" in txt and "imag" in txt:
                raise Limite("ChatGPT bateu o limite de imagens")
            if t and recusou(t[-500:]):
                raise Recusa()
    if not ultimo:
        raise RuntimeError("ChatGPT demorou demais")
    await baixar_img(pg, pg.locator(GPT_GERADA).last, ultimo, tmp)
    return tmp


async def baixar_img(pg, img, src, tmp):
    """Salva a imagem: blob/data pela própria página, http direto, senão print do elemento."""
    try:
        await _baixar_img(pg, img, src, tmp)
    except Exception:  # noqa: BLE001  fetch bloqueado: copia a imagem por um canvas
        import base64
        try:
            b64 = await img.evaluate("""el => { const c = document.createElement('canvas');
                c.width = el.naturalWidth; c.height = el.naturalHeight; c.getContext('2d').drawImage(el, 0, 0);
                return c.toDataURL('image/png').split(',')[1]; }""")
            tmp.write_bytes(base64.b64decode(b64))
        except Exception:  # noqa: BLE001  último recurso: print da imagem SEM os botões por cima
            await pg.mouse.move(0, 0)
            await pg.add_style_tag(content="button, [role=button], .overlay-container, mat-tooltip-component, .mdc-tooltip "
                                           "{ visibility: hidden !important; }")
            await pg.wait_for_timeout(800)
            await img.scroll_into_view_if_needed()
            await img.screenshot(path=str(tmp))


async def _baixar_img(pg, img, src, tmp):
    import base64
    if src.startswith(("blob:", "data:")):
        b64 = await img.evaluate("""async el => { const b = await (await fetch(el.src)).blob();
            return await new Promise(r => { const f = new FileReader(); f.onload = () => r(f.result.split(',')[1]); f.readAsDataURL(b); }); }""")
        tmp.write_bytes(base64.b64decode(b64))
    elif src.startswith("http"):
        tmp.write_bytes(await (await pg.request.get(src)).body())
    else:
        await img.screenshot(path=str(tmp))


async def gerar(ref, destino, status_arq):
    destino = Path(destino); destino.mkdir(parents=True, exist_ok=True)
    todos = pedidos()
    st = {"inicio": time.time(), "total": len(todos), "feitas": 0, "arquivos": [], "acabou": 0, "erro": ""}
    carimbo = time.strftime("%Y%m%d_%H%M")

    def salvar_st(**kw):
        st.update(kw)
        st["motores"] = dict(MOTOR)
        st["recusadas"] = list(RECUSADAS)
        Path(status_arq).write_text(json.dumps(st, ensure_ascii=False), encoding="utf-8")

    AVISAR[0] = salvar_st
    # fila única: cada motor pega a próxima capa livre; capa que falha volta pra fila e o outro motor pode pegar
    fila = [{"tag": t, "prompt": x, "pref": m, "falhas": 0, "neutro": False, "foto": f} for t, x, m, f in todos]
    em_andamento, vivos, erros, login_falta = [0], {"gemini": True, "gpt": True}, [], []

    def pegar(nome):
        for i, it in enumerate(fila):  # primeiro as dele, depois qualquer uma
            if it["pref"] == nome:
                return fila.pop(i)
        return fila.pop(0) if fila else None

    async def motor(nome, pg, fn):
        seguidas = 0
        while True:
            it = pegar(nome)
            if not it:
                if em_andamento[0] and any(v for k, v in vivos.items() if k != nome):
                    await asyncio.sleep(3); continue  # pode voltar capa do outro motor
                break
            em_andamento[0] += 1
            n = it["tag"][:2]
            fase(nome, f"Gerando a capa {n}" + (" (texto neutro)" if it["neutro"] else ""))
            try:
                arq = await fn(pg, [ref, it["foto"]] if it["foto"] else ref, it["prompt"], PERFIL / f"_{nome}_{it['tag']}.png")
                from PIL import Image
                alvo = destino / f"capa_{carimbo}_{it['tag']}.jpg"
                celular(Image.open(arq).convert("RGB")).save(alvo, quality=84)
                st["arquivos"].append(alvo.name)
                seguidas = 0
                salvar_st(feitas=st["feitas"] + 1)
            except Recusa:
                if not it["neutro"]:
                    it.update(neutro=True, prompt=reserva(it["prompt"]))
                    fila.insert(0, it)
                    fase(nome, f"Recusou a capa {n}, tentando com texto neutro")
                elif it["falhas"] < 1 and any(vivos.values()):
                    it["falhas"] += 1; it["pref"] = "gpt" if nome == "gemini" else "gemini"
                    fila.append(it)  # tenta na outra IA
                    fase(nome, f"Recusou a capa {n} de novo, passando pra outra IA")
                else:
                    RECUSADAS.append(f"capa {n}")
                    fase(nome, f"Recusou a capa {n}, pulando")
            except (Login, Limite) as e:
                fila.insert(0, it)
                vivos[nome] = False
                if isinstance(e, Login):
                    login_falta.append(str(e))
                erros.append(f"login {e}" if isinstance(e, Login) else str(e))
                fase(nome, "Falta logar" if isinstance(e, Login) else str(e))
                em_andamento[0] -= 1
                return
            except Exception as e:  # noqa: BLE001
                it["falhas"] += 1; seguidas += 1
                if it["falhas"] <= 2:
                    fila.append(it)
                else:
                    erros.append(f"capa {n}: {str(e).splitlines()[0][:100]}")
                fase(nome, f"Erro na capa {n}, tentando de novo")
                if seguidas >= 3:
                    vivos[nome] = False
                    fase(nome, f"Parou: {str(e).splitlines()[0][:100]}")
                    em_andamento[0] -= 1
                    return
            em_andamento[0] -= 1
        vivos[nome] = False
        fase(nome, "Terminou")

    salvar_st()
    async with async_playwright() as p:
        ctx = await abrir(p, False)
        try:
            g = ctx.pages[0]
            c = await ctx.new_page()
            await asyncio.gather(motor("gemini", g, gemini_uma), motor("gpt", c, gpt_uma))
        finally:
            sobrou = [f"capa {it['tag'][:2]}" for it in fila]
            if sobrou:
                erros.append("não saíram: " + ", ".join(sobrou))
            salvar_st(acabou=1, erro="login" if login_falta and not st["feitas"] else " · ".join(erros),
                      falta_login=login_falta)
            await ctx.close()


if __name__ == "__main__":
    if sys.argv[1:] == ["--login"]:
        asyncio.run(login())
    else:
        try:
            asyncio.run(gerar(*sys.argv[1:4]))
        except Exception as e:  # noqa: BLE001  (ex.: o Chrome das capas já estava aberto)
            msg = str(e)
            if "existing browser session" in msg or "sessão de navegador existente" in msg or "user data directory is already in use" in msg:
                msg = "O Chrome das capas já está aberto (janela de login?). Feche ele e tente de novo."
            Path(sys.argv[3]).write_text(json.dumps({"inicio": time.time(), "total": 0, "feitas": 0, "arquivos": [], "acabou": 1,
                                                     "erro": msg.splitlines()[0][:200]}, ensure_ascii=False), encoding="utf-8")
