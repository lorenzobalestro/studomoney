---
name: agendar-reels-diario
description: Every morning, keep each Instagram account's reels scheduled 7 days ahead (8/day) in Meta Business Suite via agendar.py (Playwright on each account's FIDE Chrome profile) and log them for the Estúdio app
---

Keep the next 7 days of Instagram reels scheduled for the user's accounts, record each one in the app's log, and finish with a short report in Brazilian Portuguese. The user never confirms posts: do everything on your own and only notify.

How to install this routine: create a Claude Code scheduled task named `agendar-reels-diario`, daily at 07:00, with this file as its prompt. Replace `<PROJETO>` below with the folder where this repository was cloned.

## Context
- Project: `<PROJETO>`. Scripts: `_sistema\agendador\` (plano.py, plano_variado.py, agendar.py, log2.py, celular.py, fone.py).
- Accounts: the user's accounts live in `_sistema\contas.json` (only on this PC, never in git; template `contas.exemplo.json`):
  - `instagram`: short name → Instagram username.
  - `business`: short name → [business_id, asset_id] from the Business Suite URL.
  - `horarios`: username → 8 fixed times per day (used by plano.py).
  Each account posts 8 reels per day, 10 at most, never more.
- Videos: every cover × every chat, rendered by the Estúdio app into each profile's "prontos" folder and shuffled (`dados.json` → `ordem`). When all combinations of an account were used, plano.py starts over and reposts them, oldest first, in a new random order. Videos longer than 90 s are skipped (Business Suite refuses them); speed them up with ffmpeg (`setpts=PTS/1.09`, `atempo=1.09`) if new ones appear.
- Caption: `Para postar/<conta>/legenda do post.txt`, exactly, line breaks and emoji included.
- Never turn on the "rótulo de IA" (AI label) on any account.
- NEVER link the accounts to each other: no Central de Contas / Accounts Center, no shared business portfolio, no "adicionar conta" inside the Business Suite app. If a profile gets banned, the others must not fall with it. Do not even suggest it.
- Log: `_sistema/agendamentos.json`, a JSON array of {"conta","arquivo","data","hora","legenda","status":"agendado","obs","criado_em"}. Append only through `log2.py conta arquivo data hora [obs]` right after each reel is scheduled. Never rewrite or remove entries. The app flips status to postado on its own.
- New accounts are released by the user in chat. Until then, do not schedule them here.

## Plan
1. If the Estúdio server doesn't answer at http://127.0.0.1:8765/api/agendados, start it: `pythonw "_sistema/estudio/Estudio.pyw"`.
2. Accounts with fixed times (listed in `horarios`): run `python _sistema/agendador/plano.py <tomorrow YYYY-MM-DD> 7`. It writes `_sistema/agendador/plano.json` with only the slots still missing in the next 7 days. Then run `python _sistema/agendador/agendar.py <username> <username> ...` (PYTHONIOENCODING=utf-8) in the background with those usernames. It opens each account's own FIDE Chrome profile (`%LOCALAPPDATA%\FIDEStu\contas\<username>`, already logged in) with Playwright, schedules every item of plano.json in the Business Suite reels composer, logs each one with log2.py, and prints "conta: X/Y agendados". Exit code 1 = some failed; reasons go to `_sistema/bot_dm/bot_dm.log` ("agendar ... falhou") and a screenshot `_sistema/agendador/erro_<conta>.png`.
3. Accounts with varied times (released accounts not in `horarios`), only after step 2 finished (plano.json gets overwritten): for each day from tomorrow to tomorrow+6 that has no entry for that account in `_sistema/agendamentos.json`, in date order, run `python _sistema/agendador/plano_variado.py <username> <that day> 1` then `python _sistema/agendador/agendar.py <username>`. plano_variado.py picks varied times per day (8/day, 1h30–2h apart).
4. If an account failed because it is logged out (page shows a login form), do not type any password: notify the user to open that account in the app ("Abrir no Chrome") and log in. Otherwise rerun the plan + agendar.py once for the failed accounts.
5. If an account's Chrome window from the app is open, Playwright can't use the profile (lock): the script fails for it; retry later in the run.

## Verify
Count agendamentos.json entries per account for the new day and compare with the plan (agendar.py only logs after Business Suite accepted the reel).

## Finish
Final message in Portuguese, one line per account (e.g. "minhaconta: 8 agendados p/ 13/12"), plus anything skipped or failed. If an account got fewer than planned, or a step needed the user, also send a PushNotification. Never publish immediately ("Compartilhar agora"), never delete posts, never more than 10 per account per day. Turn the monitors off at the end: PowerShell `(Add-Type '[DllImport("user32.dll")]public static extern int SendMessage(int h,int m,int w,int l);' -Name a -Pas)::SendMessage(0xFFFF,0x0112,0xF170,2)`.

## Status for the app (do this first and last)
`_sistema\automacoes.json` holds {"tarefas":[{id, titulo, horario, dias, o_que_faz, ultima_execucao, resultado, detalhe}]}. Change only the entry with id "agendar-reels-diario" (create it if missing); write back UTF-8, ensure_ascii=False.
- Start: ultima_execucao = now (ISO, -03:00), resultado = "rodando", detalhe = "".
- End (even on failure): resultado "ok" or "erro", detalhe one short Portuguese line (e.g. "conta1 8/8, conta2 8/8 p/ 13/12" or "parou: Instagram pediu senha da conta1").
