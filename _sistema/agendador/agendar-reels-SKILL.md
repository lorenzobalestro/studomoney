---
name: agendar-reels-diario
description: Every morning, keep each Instagram account's reels scheduled 7 days ahead (8/day) in Meta Business Suite — Julia, Cecília and Rafa via Claude in Chrome, Isa via the phone app — and log them for the Estúdio app
---

Keep the next 7 days of Instagram reels scheduled for four accounts, record each one in the app's log, and finish with a short report in Brazilian Portuguese. The user never confirms posts: do everything on your own and only notify.

## Context
- Project: `the project folder (repository root)`. Scripts: `_sistema\agendador\` (plano.py, log2.py, celular.py, fone.py, ui.sh).
- Accounts: `juliavallentes`, `ceciliatestes`, `isarochatestes`, `rafalimatestes`. Each posts 8 reels per day, 10 at most, never more.
- Videos: every cover × every chat, rendered by the Estúdio app into each profile's "prontos" folder and shuffled (`dados.json` → `ordem`). When all combinations of an account were used, plano.py starts over and reposts them, oldest first, in a new random order. Videos longer than 90 s are skipped (Business Suite refuses them); speed them up with ffmpeg (`setpts=PTS/1.09`, `atempo=1.09`) if new ones appear.
- Caption: `Para postar/<conta>/legenda do post.txt`, exactly, line breaks and emoji included.
- No account uses the "rótulo de IA" (AI label), Isa and Rafa included. Never turn it on.
- NEVER link the accounts to each other: no Central de Contas / Accounts Center, no shared business portfolio, no "adicionar conta" inside the Business Suite app. If a profile gets banned, the others must not fall with it. Do not even suggest it.
- Log: `_sistema/agendamentos.json`, a JSON array of {"conta","arquivo","data","hora","legenda","status":"agendado","obs","criado_em"}. Append only through `log2.py conta arquivo data hora [obs]` right after each reel is scheduled. Never rewrite or remove entries. The app flips status to postado on its own.
- Times (America/Sao_Paulo): juliavallentes 08:30–12:00, ceciliatestes 08:45–12:15, isarochatestes 08:40–12:10, rafalimatestes 08:35–12:05, every 30 min, 8 per day.

## Plan
1. If the Estúdio server doesn't answer at http://127.0.0.1:8765/api/agendados, start it: `pythonw "_sistema/estudio/Estudio.pyw"`.
2. Run `python _sistema/agendador/plano.py <tomorrow YYYY-MM-DD> 7`. It writes `_sistema/agendador/plano.json` with only the slots still missing in the next 7 days (normally just the 8 of day +7 per account; more if an earlier run failed). Each item has conta, data, hora, path, arquivo.

## Isa — phone (Meta Business Suite app, logged in as isarochatestes)
- Phone: `adb` (comes with scrcpy; with more than one device, set ADB_SERIAL). Keep the scrcpy window open (title "Claude no celular"; start it with scrcpy if it isn't running).
- Put the caption in the phone's clipboard once: `Set-Clipboard` with the caption (LF line breaks only), then focus the scrcpy window and send Ctrl+V once (scrcpy syncs the clipboard). fone.py pastes it with KEYCODE_PASTE.
- Run `python _sistema/agendador/celular.py isarochatestes` in the background (MSYS_NO_PATHCONV=1 in Git Bash). It skips slots already logged, schedules each reel through "Programar para mais tarde" and logs it. If it stops, look at the screen with `bash _sistema/agendador/ui.sh`. If it stopped on the reel screen ("Opções de programação"), finish that one with `python fone.py --finish YYYY-MM-DD HH MM`, log it with log2.py, and run celular.py again. Never tap "Compartilhar reel" with "Postar agora" selected.

## Julia, Cecília and Rafa — Chrome (Meta Business Suite web)
Use Claude in Chrome. Load in one ToolSearch call: tabs_context_mcp, navigate, computer, find, javascript_tool, file_upload, browser_batch, tabs_close_mcp. Never type passwords, never solve captchas, never accept terms. If a login asks for a password or a code, stop that account and report it in a PushNotification.

Business Suite IDs:
- juliavallentes: business_id=1540024014633573, asset_id=1454416347756318
- ceciliatestes: business_id=2780825025654257, asset_id=1552297117957378
- rafalimatestes: business_id=3712241365602483, asset_id=1568812979629240

Check which account Business Suite is on: open the reels composer URL of the account and look for the account handle in the "Compartilhar em" box. Switching accounts needs instagram.com logged in on the other account (Mais → Trocar de conta lists saved profiles only if they are still logged in). If it shows a login form, stop and notify: the user must log in.
After instagram.com is on the right account: business.facebook.com → "Seus perfis" → "Sair"; on the login page run `window.open=function(u){location.href=u;return null}` and click "Continuar com o Instagram" via JS. Never use "Entre com outra conta".

One reel (batch two reels per browser_batch only if their files total under 10 MB — file_upload refuses more than 10.4 MB per call):
1. Navigate to `https://business.facebook.com/latest/reels_composer/?asset_id=<asset>&business_id=<biz>`, wait 4 s.
2. JS: intercept the picker and open it: `const oc=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type==='file'){if(!this.isConnected){this.style.display='none';document.body.appendChild(this);}return;}return oc.call(this)};[...document.querySelectorAll('[role=button],button')].find(e=>e.textContent.trim()==='Adicionar vídeo').click()`
3. find "hidden file-input" (ref changes; look it up every time), file_upload the path, wait 5 s.
4. JS focus `[contenteditable=true]`, computer `type` the caption, click (700,450). JS check: innerText starts with the caption and the page shows the file's first 6 characters.
5. JS: wait 5 s, then twice click the last enabled button whose text is exactly "Avançar", 3 s apart.
6. Click the "Programar" tab (302,173), wait 2 s. Click the date field (185,301), then JS-click the role=button whose aria-label ends with `, D December YYYY`.
7. Click the hour (323,301) and type HH; click the minutes (345,301) and type MM; click (700,500). Guard with JS: inputs with aria-label "horas"/"minutos" have aria-valuenow equal to H (no leading zero) and M, and the first input's value is "D de <mês> de YYYY". If not, stop.
8. Click "Programar" (822,708), wait 7 s (use a computer wait, not a JS sleep: the page navigates). Success = URL contains scheduled_posts. Then log it with log2.py.
9. "Seu vídeo pode ser silenciado" is normal: schedule anyway, obs "Meta avisou: áudio pode ser silenciado (direitos autorais)".

## Verify
For each web account open `https://business.facebook.com/latest/posts/scheduled_posts?asset_id=<asset>&business_id=<biz>` and count the "D de dezembro HH:MM" entries for the new day. For Isa, count agendamentos.json entries. Compare with the plan.

## Finish
Close your tabs. Final message in Portuguese, one line per account (e.g. "juliavallentes: 8 agendados p/ 13/12 (08:30–12:00)"), plus anything skipped or failed. If an account got fewer than planned, or a step needed the user, also send a PushNotification. Never publish immediately ("Compartilhar agora"), never delete posts, never more than 10 per account per day. Turn both monitors off at the end: PowerShell `(Add-Type '[DllImport("user32.dll")]public static extern int SendMessage(int h,int m,int w,int l);' -Name a -Pas)::SendMessage(0xFFFF,0x0112,0xF170,2)`.

## Status for the app (do this first and last)
`_sistema\automacoes.json` holds {"tarefas":[{id, titulo, horario, dias, o_que_faz, ultima_execucao, resultado, detalhe}]}. Change only the entry with id "agendar-reels-diario"; write back UTF-8, ensure_ascii=False.
- Start: ultima_execucao = now (ISO, -03:00), resultado = "rodando", detalhe = "".
- End (even on failure): resultado "ok" or "erro", detalhe one short Portuguese line (e.g. "Julia 8/8, Cecília 8/8, Isa 8/8 p/ 13/12" or "parou: Instagram pediu senha da Julia").
