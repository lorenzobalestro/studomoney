Preciso que você monte e agende uma nova conta de Instagram da equipe, igual já está feito para as contas que existem (@juliavallentes, @ceciliatestes, @isarochatestes).

Antes de começar, me pergunte só o que faltar destes dados, tudo numa pergunta só:
- o @ da conta nova;
- a pasta com as fotos da pessoa (para as capas);
- se ela vai postar pelo Business Suite no Chrome ou pelo app Meta Business Suite no celular.

Depois disso faça tudo sozinho, sem pedir confirmação a cada passo. Só me chame quando precisar de login ou de algo que só eu posso fazer.

## Contexto (leia antes de começar)
- Projeto: `the project folder (repository root)`.
- App Estúdio de Recortes: código em `_sistema/estudio/`, API em http://127.0.0.1:8765. Se não responder, inicie com `pythonw "_sistema/estudio/Estudio.pyw"`.
- Estado do app: `_sistema/estudio/dados.json` (perfis, ordem, videos). Os perfis novos ficam em `Perfis/<conta>/`, com as pastas `Fotos capas/`, `Fotos modelo/` e `Videos prontos/`.
- Use a API do app (/api/perfis/criar, /api/gerar, /api/videos/embaralhar etc.). Não edite o dados.json com o servidor ligado.
- Para ver como uma conta foi montada, use a Isa como modelo: perfil p3, `Perfis/isarochatestes/`, 6 capas × todas as conversas ativas, embaralhadas.
- Capas: use as fotos reais que a própria pessoa me mandou, na pasta indicada.
- Scripts de agendamento: `_sistema/agendador/` (plano.py, log2.py, celular.py, fone.py).
- Passo a passo completo do agendamento (Business Suite web e celular): `_sistema/agendador/agendar-reels-SKILL.md`. Siga esse arquivo.
- Registro: todo reel agendado entra em `_sistema/agendamentos.json` via `log2.py`, logo depois de agendado.

## O que fazer
1. Criar o perfil da conta nova no Estúdio, usando as fotos da pessoa.
2. Montar 6 capas e gerar um vídeo para cada capa × cada conversa ativa. Embaralhar.
3. Criar `Para postar/<conta>/legenda do post.txt` com a mesma legenda das outras contas.
4. Incluir a conta no `HORAS` do `plano.py`. Os horários vão de manhã até meio-dia, a cada 30 min, e não podem bater com os das contas que já existem: escolha minutos livres, olhando os que já estão lá.
5. Agendar 8 reels por dia, 7 dias à frente, pelo meio que eu indicar. Vídeos com mais de 90 s: acelerar com ffmpeg (`setpts=PTS/1.09`, `atempo=1.09`).
6. Conferir na lista de programados que deu 8 por dia, sem horário duplicado.
7. Adicionar a conta ao `SKILL.md` do agendamento diário (contas, IDs do Business Suite, horários) e atualizar `_sistema/automacoes.json`.
8. No fim, desligar os dois monitores (o comando está no SKILL.md) e me mandar um resumo curto em português.

## Regras (obrigatórias)
- SEM rótulo de IA em nenhuma conta. Nunca ative.
- NUNCA vincule as contas entre si: nada de Central de Contas, portfólio empresarial compartilhado ou "adicionar conta" dentro do Business Suite. Se um perfil cair, os outros não podem cair junto.
- Você não digita senhas nem resolve captcha. Se o Instagram ou o Business Suite pedir login, deixe a tela de login aberta e me avise que eu entro.
- Para trocar a conta do Business Suite, siga esta ordem:
  1. Saia do Business Suite (Seus perfis > Sair).
  2. Eu entro no Instagram da conta nova.
  3. Você usa "Continuar com o Instagram".

  Se o Business Suite ficar logado em outra conta, ele puxa o Instagram de volta para ela.
- Nunca use "Compartilhar agora" nem "Postar agora": sempre Programar. Máximo de 10 reels por conta por dia.
- Postagens só de manhã até meio-dia.
- Não mexa nos agendamentos das outras contas.
