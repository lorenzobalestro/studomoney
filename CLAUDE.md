# Regras do projeto (Estúdio de Recortes / studomoney)

- Responda em português, curto e direto.
- O usuário faz as tarefas de vídeo dentro do app. No começo de uma tarefa sobre os vídeos, leia `_sistema/estudio/dados.json` (`atividade` com tipo "voce" = ações do usuário; `videos` = marca bom/ruim, nota, capa/conversa/legenda/música) em vez de perguntar o que ele fez.
- Para agir no app, prefira a API com o servidor rodando (http://127.0.0.1:8765): `GET /api/estado`, `/api/videos`; `POST /api/gerar`, `/api/videos/refazer`, `/api/videos/refazer_lote`, `/api/perfis/trocar|criar|renomear`. O servidor guarda `dados.json` na memória e sobrescreve o arquivo: não edite `dados.json` à mão com o app aberto.
- Perfis: `dados.json` → `perfis` + `perfil` ativo. Cada perfil tem suas fotos e vídeos prontos; conversas, músicas e legendas são compartilhadas. Perfil p1 usa as pastas da raiz; os outros vivem em `Perfis/<nome>/`.
- Nunca apague arquivos de vez: mova para `_arquivo/`.
- Depois de editar `servidor.py` ou `chat.py`, o servidor reinicia sozinho quando nada está rodando e a janela recarrega quando `web/` muda. Não mate o servidor pelo chat de dentro do app: o Claude roda dentro dele.
- Contas do Instagram: aba Contas do app; cada conta tem um perfil de Chrome próprio em `%LOCALAPPDATA%\FIDEStu\contas\<conta>`. Nunca ligue as contas entre si (Central de Contas / portfólio da Meta). Você não digita senhas nem resolve captcha: deixe a tela de login aberta e peça ao usuário.
- Bot de DM: `_sistema/bot_dm/bot_dm.py` (`--seco` testa sem enviar; `--login <conta>`; `--conta <conta>`). Roda pela tarefa do Windows "FIDE Bot DM comentarios" (criada por `agendar_tarefa.ps1`). Contas e texto da DM ficam no topo do arquivo.
- Agendar reels/stories: `_sistema/rotinas/` (prompts das rotinas e conta nova), `_sistema/agendador/agendar.py`, `plano.py`/`plano_variado.py` e `_sistema/stories/semana.py`. Contas em `_sistema/contas.json` (só no PC; modelo em `contas.exemplo.json`). Registro em `_sistema/agendamentos.json` (aba Agendados do app).


## Celular (Android no USB)
- O celular fica espelhado no PC pelo **scrcpy** (botão **Celular** no topo do app, ou o atalho "Celular"). O usuário mexe nele com o mouse.
- Você mexe nele pelo adb, com o ajudante `python _sistema/ferramentas/celular.py`:
  - `tela [nome]` tira print (reduzido pela metade) e diz o caminho: abra a imagem para ver a tela;
  - `toque X Y`, `arrastar X1 Y1 X2 Y2`, `texto "..."`, `tecla voltar|inicio|enter`, `abrir com.whatsapp`;
  - `enviar ARQUIVO` manda foto/vídeo pra galeria do celular.
  - Coordenadas lidas no print reduzido: multiplique por 2 antes de tocar. Tire um print depois de cada toque para conferir.
- `GET /api/celular` diz se o celular está conectado. Status `unauthorized` = o usuário precisa desbloquear o celular e tocar em **Permitir** em "Permitir depuração USB?". Isso não dá pra fazer por você.
- Antes de enviar mensagem, postar ou apagar algo pelo celular, confirme com o usuário.
