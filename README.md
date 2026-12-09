# studomoney (Estúdio de Recortes / FIDE Stu)

App local para montar vídeos curtos (reels) de "recortes de conversa": junta capa/foto de modelo + print de conversa + legenda + música, gera os vídeos, organiza por perfil (conta), separa o que vai ser postado e ajuda a postar.

Vem junto:
- **O app** (abre pelo atalho **studomoney**, janela "FIDE Stu").
- **O Claude dentro do app** (botão **Claude** no topo). Cada pessoa entra com a **própria conta** do Claude (botão **Entrar/Sair** no chat). O chat começa vazio em cada PC.
- **Contas do Instagram**: cada conta abre num Chrome separado (aba **Contas** do app), e as contas nunca se misturam.
- **Bot de DM** (`_sistema/bot_dm/`): quem comenta "teste" nos reels recebe uma DM automática.
- **Agendador** (`_sistema/agendador/`) e **stories** (`_sistema/stories/`): roteiros para o Claude agendar reels e stories no Meta Business Suite.
- **O celular no PC**: o Android ligado no USB aparece numa janela (scrcpy) e o Claude também consegue mexer nele.

Vídeos, fotos, músicas, fontes, conversas antigas do Claude e os dados de cada PC **não** vêm junto.

---

## Para o Claude: como instalar e deixar tudo pronto (siga na ordem, sozinho)

Você está instalando este projeto no PC (Windows) de um parceiro do autor. Faça tudo você mesmo. Só peça ao usuário o que é dele: login do Claude, login das contas do Instagram e tocar em **Permitir** no celular. Você nunca digita senha.

1. **Clonar ou atualizar** numa pasta fora do OneDrive:
   ```powershell
   if (Test-Path "$env:USERPROFILE\studomoney\.git") { git -C "$env:USERPROFILE\studomoney" pull } else { git clone https://github.com/lorenzobalestro/studomoney "$env:USERPROFILE\studomoney" }
   cd "$env:USERPROFILE\studomoney"
   ```
   Se não tiver git: `winget install Git.Git`, feche e abra o PowerShell e clone de novo.
   **Atualizando uma instalação antiga:** o `git pull` não mexe nos dados do PC (`dados.json`, `chat.json`, vídeos, contas logadas): esses arquivos não estão no repositório. Se o pull reclamar de arquivo local alterado, rode `git stash` e depois `git pull` de novo.

2. **Rodar o instalador** (numa janela do PowerShell que o usuário veja, porque o login abre o navegador):
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\instalar.ps1
   ```
   Ele instala pelo `winget`: Git, Python, Node.js, FFmpeg, scrcpy (traz o `adb`) e o Google Chrome se faltar. Depois instala Pillow, numpy e Playwright (Python), o **Claude Code** e o Electron (janela do app). Também:
   - abre o **login do Claude** se ainda não estiver logado: o usuário entra com a conta dele;
   - cria as pastas de mídia e os atalhos **studomoney** e **Celular** na Área de Trabalho.

   Se ele avisar `falta: ...`, feche e abra o PowerShell (para atualizar o PATH) e rode de novo. O que já está instalado é pulado.

3. **Abrir o app:** atalho **studomoney**. O servidor sobe em http://127.0.0.1:8765. Confira com `curl http://127.0.0.1:8765/api/estado`.

4. **Contas do Instagram** (aba **Contas** do app): cada conta é um perfil de Chrome só dela, em `%LOCALAPPDATA%\FIDEStu\contas\<conta>`. Crie as contas do usuário lá e peça para ele fazer o login em cada janela que abrir.
   **Nunca ligue as contas entre si** (Central de Contas / portfólio da Meta): risco de banimento.

5. **Bot de DM** (opcional): responde quem comenta "teste" com uma DM.
   - Ponha as contas **do usuário** em `_sistema/contas.json` (o instalador cria a partir de `contas.exemplo.json`; fica só neste PC, nunca no git): `instagram` (apelido → @), `business` (business_id e asset_id da URL do Business Suite), `horarios` (8 horários fixos por conta, opcional) e `stories`. O texto da DM é a lista `MENSAGEM` em `_sistema/bot_dm/bot_dm.py`.
   - Teste sem enviar nada: `python _sistema/bot_dm/bot_dm.py --seco`.
   - Só ler comentários e DMs (sem mandar nada) e preencher a aba **Interações** do app: `python _sistema/bot_dm/bot_dm.py --ler`.
   - A aba **Interações** mostra, por conta, quem comentou "teste" e quem mandou mensagem (respondido ou não). Ela lê `_sistema/bot_dm/interacoes.json`, que o bot grava a cada rodada.
   - Deixe rodando sozinho a cada 15 minutos:
     ```powershell
     powershell -ExecutionPolicy Bypass -File .\_sistema\bot_dm\agendar_tarefa.ps1
     ```

6. **Celular** (opcional, Android):
   1. No celular: Configurações > Sobre o telefone > toque 7 vezes em "Número da versão".
   2. Em Opções do desenvolvedor, ligue **Depuração USB**.
   3. Ligue o cabo. No celular aparece "Permitir depuração USB?": marque **Sempre permitir** e toque em **Permitir**.
   4. `adb devices` tem que mostrar `device` (`unauthorized` = falta o passo 3).
   5. Abra pelo botão **Celular** no app ou pelo atalho **Celular**.

6b. **Rotinas do Claude** (opcional): em `_sistema/rotinas/` estão os prompts das tarefas agendadas (agendar reels todo dia às 07:00, conferir posts à noite) e o roteiro para montar uma conta nova. Crie cada uma como tarefa agendada do Claude Code, trocando `<PROJETO>` pela pasta deste repositório.

7. **Fontes (opcional):** o motor usa as fontes do iPhone (SF Pro) em `_sistema/fontes/` (`SF-Pro-Display-Bold.otf`, `SF-Pro-Display-Semibold.otf`, `SF-Pro-Text-Bold.otf`, `SF-Pro-Text-Semibold.otf`). Têm licença da Apple e não vão no repositório. Sem elas o app usa a Segoe UI. Para o visual de iPhone, baixe em https://developer.apple.com/fonts/ e coloque nessa pasta.

8. **Mídia:** as pastas já existem vazias (tabela abaixo). O usuário coloca o material dele nelas.

Depois, leia `CLAUDE.md` (regras do projeto) e avise o usuário do que ficou pronto e do que falta ele fazer (logins).

---

## Como o projeto está organizado

```
studomoney/
├─ README.md              este guia
├─ CLAUDE.md              regras para o Claude trabalhar no projeto
├─ instalar.ps1           instala tudo (pode rodar de novo)
├─ _sistema/              código
│  ├─ estudio/            o app
│  │  ├─ servidor.py      API local (porta 8765): perfis, vídeos, contas, aprovação, postagem
│  │  ├─ chat.py          chat com o Claude dentro do app + login da conta
│  │  ├─ celular.py       espelho do celular (scrcpy) e status do adb
│  │  ├─ chat_contexto.md instruções que o chat do app passa ao Claude
│  │  ├─ Estudio.pyw      abre o app numa janela do Edge (reserva)
│  │  ├─ app/             janela Electron
│  │  └─ web/             interface (index.html, app.js, app.css)
│  ├─ montar.py           motor que monta cada vídeo (Pillow + ffmpeg)
│  ├─ legendas.json       banco de legendas
│  ├─ bot_dm/             bot comentário "teste" → DM (Playwright + Chrome de cada conta)
│  ├─ agendador/          roteiros de agendamento de reels (Business Suite web e celular)
│  ├─ stories/            stories da semana (1 por conta por dia)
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
| `Para aprovar` | vídeos esperando aprovação no app |
| `Para postar/<conta>/` | vídeos separados para postar + `legenda do post.txt` |
| `Stories` | fotos dos stories |
| `_arquivo/` | lixeira: nada é apagado, vai pra cá |

O estado do app (`_sistema/estudio/dados.json`) e o chat (`chat.json`) são criados sozinhos na primeira vez que abre.
