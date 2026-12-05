# studomoney (Estúdio de Recortes)

App local para montar vídeos curtos (reels) de "recortes de conversa": junta capa/foto de modelo + print de conversa + legenda + música, gera os vídeos, organiza por perfil (conta) e separa o que vai ser postado.

Este repositório tem **o código do app e as conversas com o Claude** que construíram ele. Vídeos, fotos, músicas e fontes **não** vêm junto (ficam só no PC de cada um).

---

## Para o Claude: como instalar (siga na ordem)

Você está ajudando um amigo do autor a usar este projeto. Faça isto:

1. **Clonar** numa pasta fora do OneDrive, por exemplo:
   ```powershell
   git clone https://github.com/lorenzobalestro/studomoney "$env:USERPROFILE\studomoney"
   cd "$env:USERPROFILE\studomoney"
   ```
   O caminho da pasta importa: as conversas ficam ligadas a ele. Depois de instalar, não mova a pasta (se mover, rode o passo 2 de novo).

2. **Rodar o instalador:**
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\instalar.ps1
   ```
   Ele:
   - copia as conversas de `chats/claude-code/*.jsonl` para `~/.claude/projects/<caminho-da-pasta-codificado>/`, assim o Claude Code enxerga elas como conversas deste projeto (`claude --resume` lista todas);
   - restaura o chat de dentro do app (`chats/app/chat.json` → `_sistema/estudio/chat.json`), que continua a sessão `86dc7b03-...`;
   - instala `pillow`, o Electron (em `%LOCALAPPDATA%\EstudioRecortes\electron`) e cria o atalho **studomoney** na Área de Trabalho.

3. **Conferir o que falta** (o instalador avisa): Python 3, `ffmpeg` no PATH, Node/npm e o Claude Code (`claude`). Instale o que faltar com `winget` (ex.: `winget install Gyan.FFmpeg`).

4. **Fontes:** o motor usa as fontes do iPhone (SF Pro) em `_sistema/fontes/`:
   `SF-Pro-Display-Bold.otf`, `SF-Pro-Display-Semibold.otf`, `SF-Pro-Text-Bold.otf`, `SF-Pro-Text-Semibold.otf`.
   Elas têm licença da Apple e não vão no repositório: peça ao usuário para baixar de https://developer.apple.com/fonts/ e colocar nessa pasta.

5. **Mídia:** as pastas já existem vazias. O usuário coloca o material dele nelas (tabela abaixo). Sem mídia o app abre, mas não tem o que montar.

6. **Abrir:** atalho **studomoney** ou `pythonw _sistema\estudio\Estudio.pyw`. O servidor sobe em http://127.0.0.1:8765.

Depois, leia `chats/INDICE.md` para saber o que já foi feito em cada conversa e `CLAUDE.md` para as regras de trabalho do projeto.

---

## Como o projeto está organizado

```
studomoney/
├─ README.md              este guia
├─ CLAUDE.md              regras para o Claude trabalhar no projeto
├─ instalar.ps1           instala tudo e importa as conversas
├─ chats/
│  ├─ INDICE.md           lista das conversas (data, assunto)
│  ├─ app/chat.json       histórico do chat de dentro do app
│  └─ claude-code/*.jsonl as conversas do Claude Code (sem os prints, texto completo)
├─ _sistema/              código
│  ├─ estudio/            o app
│  │  ├─ servidor.py      API local (porta 8765) + regras de perfis, vídeos, postagem
│  │  ├─ chat.py          chat com o Claude dentro do app (claude -p --resume)
│  │  ├─ chat_contexto.md instruções que o chat do app passa ao Claude
│  │  ├─ Estudio.pyw      abre o app numa janela do Edge
│  │  ├─ app/             janela Electron (main.js, preload.js)
│  │  └─ web/             interface (index.html, app.js, app.css)
│  ├─ montar.py           motor que monta cada vídeo (Pillow + ffmpeg)
│  ├─ legendas.json       banco de legendas
│  ├─ gerador/            gerador de conversas falsas em vídeo (HyperFrames)
│  ├─ ferramentas/        scripts avulsos: baixar, recortar, organizar, qualidade, views...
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
| `_arquivo/` | lixeira: nada é apagado, vai pra cá |

O estado do app (`_sistema/estudio/dados.json`) é criado sozinho na primeira vez que abre.
