---
name: conferir-posts-instagram
description: Daily check that the scheduled Instagram reels of the user's accounts were published, then notify the user
---

Check whether today's scheduled Instagram reels were really published, and tell the user the result. Reply in Brazilian Portuguese, short and plain.

How to install this routine: create a Claude Code scheduled task named `conferir-posts-instagram`, daily in the evening, with this file as its prompt. Replace `<PROJETO>` below with the folder where this repository was cloned.

Context: the user posts 8 reels per day on each account listed in `<PROJETO>\_sistema\contas.json` (`instagram`), scheduled in Meta Business Suite. The schedule log is `_sistema/agendamentos.json`: a JSON array of {conta, arquivo, data (YYYY-MM-DD), hora (HH:MM), legenda, status, obs, criado_em}. The app "Estúdio de Recortes" runs an API on http://127.0.0.1:8765 and has an "Agendados" tab that reads that log.

Steps:
1. Read `_sistema/agendamentos.json` and keep today's entries. If there are none, report "nenhum reel agendado para hoje" and stop.
2. Use a browser tool. Open a new tab. For each account, open https://www.instagram.com/<conta>/reels/ and count how many reels were posted today. Only read the pages: don't like, comment, follow or change anything, and don't log in or out. If Instagram shows a login wall, say so and use the log alone.
3. Compare: expected count per account (entries today) against the count seen.
4. If an entry's time has passed but the reel is missing, add an "obs" note to that entry in `_sistema/agendamentos.json`: read, modify, write back keeping the same shape and UTF-8, without removing other entries. Leave the status field alone, because the app server manages it.
5. Close the tab you opened.
6. Final message: one line per account, e.g. "conta1: 8/8 postados" or "conta2: 6/8 — faltam 11:45 e 12:15". If anything is missing, also send a PushNotification with that same short summary.

Never schedule, post or delete anything.

## Status for the app (do this first and last)
`<PROJETO>\_sistema\automacoes.json` holds {"tarefas":[{id, titulo, horario, dias, o_que_faz, ultima_execucao, resultado, detalhe}]}. The app shows it in its Automações panel. Change only the entry whose id is "conferir-posts-instagram" (create it if missing). Read the file, modify that entry, and write it back as UTF-8 with ensure_ascii=False.
- At the very start: ultima_execucao = now (ISO with -03:00), resultado = "rodando", detalhe = "".
- At the very end, even if the run failed or stopped early: resultado = "ok" or "erro", and detalhe = one short Portuguese line with the outcome.
