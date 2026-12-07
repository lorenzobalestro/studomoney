---
name: conferir-posts-instagram
description: Daily check that the scheduled Instagram reels of juliavallentes and ceciliatestes were published, then notify the user
---

Check whether today's scheduled Instagram reels were really published, and tell the user the result. Reply in Brazilian Portuguese, short and plain.

Context: the user posts 8 reels per day on each of two Instagram accounts, juliavallentes and ceciliatestes, scheduled in Meta Business Suite. Project folder: `the project folder (repository root)`. The schedule log is `_sistema/agendamentos.json`: a JSON array of {conta, arquivo, data (YYYY-MM-DD), hora (HH:MM), legenda, status, obs, criado_em}. The user's app "Estúdio de Recortes" runs an API on http://127.0.0.1:8765 and has an "Agendados" tab that reads that log.

Steps:
1. Read `_sistema/agendamentos.json` and keep today's entries. If there are none, report "nenhum reel agendado para hoje" and stop.
2. Use Claude in Chrome (tools mcp__claude-in-chrome__*: load them with ToolSearch in a single call). Open a new tab. For each account, open https://www.instagram.com/<conta>/reels/ and count how many reels were posted today. Only read the pages: don't like, comment, follow or change anything, and don't log in or out. If Instagram shows a login wall, say so and use the log alone.
3. Compare: expected count per account (entries today) against the count seen.
4. If an entry's time has passed but the reel is missing, add an "obs" note to that entry in `_sistema/agendamentos.json`: read, modify, write back keeping the same shape and UTF-8, without removing other entries. Leave the status field alone, because the app server manages it.
5. Close the tab you opened.
6. Final message: one line per account, e.g. "juliavallentes: 8/8 postados" or "ceciliatestes: 6/8 — faltam 11:45 e 12:15". If anything is missing, also send a PushNotification with that same short summary.

Never schedule, post or delete anything.

## Status for the app (do this first and last)
`the project folder (repository root)\_sistema\automacoes.json` holds {"tarefas":[{id, titulo, horario, dias, o_que_faz, ultima_execucao, resultado, detalhe}]}. The user's app shows it in its Automações panel, and the user relies on it to know what ran. Change only the entry whose id is "conferir-posts-instagram". Read the file, modify that entry, and write it back as UTF-8 with ensure_ascii=False.
- At the very start: ultima_execucao = now (ISO with -03:00), resultado = "rodando", detalhe = "".
- At the very end, even if the run failed or stopped early: resultado = "ok" or "erro", and detalhe = one short Portuguese line with the outcome (for example "Julia 8/8, Cecília 8/8" or "parou: Instagram pediu senha da Julia").