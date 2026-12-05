# studomoney (Estúdio de Recortes)

App local para montar vídeos curtos (reels) de "recortes de conversa": junta capa/foto de modelo + print de conversa + legenda + música, gera os vídeos, organiza por perfil (conta) e separa o que vai ser postado.

Vem junto:
- **O app** (abre pelo atalho **studomoney**).
- **O Claude dentro do app** (botão **Claude** no topo). Cada pessoa entra com a **própria conta** do Claude.
- **O celular no PC**: o Android ligado no USB aparece numa janela (scrcpy) e o Claude também consegue mexer nele.
- **As conversas com o Claude** que construíram o projeto, prontas para continuar.

Vídeos, fotos, músicas e fontes **não** vêm junto (ficam só no PC de cada um).

---

## Para o Claude: como instalar (siga na ordem)

Você está ajudando um amigo do autor a instalar este projeto no PC dele (Windows). Faça isto:

1. **Clonar** numa pasta fora do OneDrive:
   ```powershell
   git clone https://github.com/lorenzobalestro/studomoney "$env:USERPROFILE\studomoney"
   cd "$env:USERPROFILE\studomoney"
   ```
   Se não tiver git: `winget install Git.Git`, feche e abra o PowerShell e clone de novo.
   O caminho da pasta importa, porque as conversas ficam ligadas a ele. Não mova a pasta depois. Se mover, rode o instalador de novo.

2. **Rodar o instalador** (em uma janela do PowerShell que o usuário veja, porque o login abre o navegador):
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\instalar.ps1
   ```
   Ele baixa e instala pelo `winget`: Git, Python, Node.js, FFmpeg e scrcpy (espelho do celular, já traz o `adb`). Depois instala o Pillow, o **Claude Code** (`npm i -g @anthropic-ai/claude-code`) e o Electron (janela do app).
   Também:
   - abre o **login do Claude**: o usuário entra com a conta dele no navegador;
   - copia as conversas de `chats/claude-code/` para `~/.claude/projects/<pasta-codificada>/` (aparecem no `claude --resume`);
   - restaura o chat de dentro do app (`chats/app/chat.json`);
   - cria os atalhos **studomoney** e **Celular** na Área de Trabalho.

   Se ele avisar `falta: ...`, feche e abra o PowerShell (para atualizar o PATH) e rode de novo. O que já estiver instalado é pulado.

3. **Celular** (opcional, Android):
   1. No celular: Configurações > Sobre o telefone > toque 7 vezes em "Número da versão". Isso ativa as Opções do desenvolvedor.
   2. Em Opções do desenvolvedor, ligue **Depuração USB**.
   3. Ligue o cabo no PC. No celular aparece "Permitir depuração USB?": marque **Sempre permitir** e toque em **Permitir**.
   4. Confira com `adb devices`: tem que aparecer `device`. Se aparecer `unauthorized`, falta o passo 3.
   5. Abra pelo botão **Celular** no app ou pelo atalho **Celular**.

4. **Fontes (opcional):** o motor usa as fontes do iPhone (SF Pro) em `_sistema/fontes/`. Os arquivos são `SF-Pro-Display-Bold.otf`, `SF-Pro-Display-Semibold.otf`, `SF-Pro-Text-Bold.otf` e `SF-Pro-Text-Semibold.otf`.
   Elas têm licença da Apple e por isso não vão no repositório. Sem elas, o app usa a Segoe UI do Windows. Para o visual de iPhone, o usuário baixa em https://developer.apple.com/fonts/ e coloca nessa pasta.

5. **Mídia:** as pastas já existem vazias (tabela abaixo). O usuário coloca o material dele nelas.

6. **Abrir:** atalho **studomoney**. O servidor sobe em http://127.0.0.1:8765.
   No chat (botão **Claude**), o botão **Entrar/Sair** mostra e troca a conta do Claude usada neste PC.

Depois, leia `CLAUDE.md` (regras do projeto, como mexer no celular) e `chats/INDICE.md` (o que já foi feito em cada conversa).

---

## Como o projeto está organizado

```
studomoney/
├─ README.md              este guia
├─ CLAUDE.md              regras para o Claude trabalhar no projeto (app + celular)
├─ instalar.ps1           instala tudo e importa as conversas
├─ chats/
│  ├─ INDICE.md           lista das conversas (data, assunto)
│  ├─ app/chat.json       histórico do chat de dentro do app
│  └─ claude-code/*.jsonl conversas do Claude Code (texto completo, sem os prints)
├─ _sistema/              código
│  ├─ estudio/            o app
│  │  ├─ servidor.py      API local (porta 8765): perfis, vídeos, postagem
│  │  ├─ chat.py          chat com o Claude dentro do app + login da conta
│  │  ├─ celular.py       espelho do celular (scrcpy) e status do adb
│  │  ├─ chat_contexto.md instruções que o chat do app passa ao Claude
│  │  ├─ Estudio.pyw      abre o app numa janela do Edge (reserva)
│  │  ├─ app/             janela Electron
│  │  └─ web/             interface (index.html, app.js, app.css)
│  ├─ montar.py           motor que monta cada vídeo (Pillow + ffmpeg)
│  ├─ legendas.json       banco de legendas
│  ├─ gerador/            gerador de conversas em vídeo (HyperFrames)
│  ├─ ferramentas/        scripts avulsos; celular.py = Claude mexendo no celular
│  └─ fontes/             fontes SF Pro (colocar à mão)
└─ pastas de mídia (vazias no repo)
```

| Pasta | O que vai nela |
|---|---|
| `1 - Recortes flavinha` | recortes de conversa principais (`001_...mp4`) |
| `2 - Recortes mesmo formato (outros perfis)` | recortes no mesmo formato, de outros perfis |
| `3 - Recortes formato parecido`, `4 - Selfies espelho`, `5 - Estilo cabelo` | outros materiais de referência |
| `Originais/` | vídeos originais baixados |
| `Fotos capas`, `Fotos modelo` | fotos do Perfil 1 |
| `6 - Videos prontos` | vídeos montados do Perfil 1 |
| `Perfis/<nome>/` | outros perfis (cada um com Fotos capas, Fotos modelo, Videos prontos) |
| `Músicas` | músicas para os vídeos |
| `Para postar/<conta>/` | vídeos separados para postar + `legenda do post.txt` |
| `Stories` | stories |
| `_arquivo/` | lixeira: nada é apagado, vai pra cá |

O estado do app (`_sistema/estudio/dados.json`) é criado sozinho na primeira vez que abre.
