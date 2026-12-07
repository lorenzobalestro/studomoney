# Cria a tarefa do Windows que roda o bot de DM a cada 15 minutos (so com o usuario logado no PC).
# Rode depois de logar as contas no app (aba Contas) ou com:  python bot_dm.py --login <conta>
$aqui = $PSScriptRoot
$py = (Get-Command pythonw -ErrorAction SilentlyContinue).Source
if (-not $py) { Write-Warning "pythonw nao encontrado"; exit 1 }
$acao = New-ScheduledTaskAction -Execute $py -Argument "-X utf8 `"$aqui\bot_dm.py`"" -WorkingDirectory $aqui
$gatilho = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(2) -RepetitionInterval (New-TimeSpan -Minutes 15)
$config = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName "FIDE Bot DM comentarios" -Action $acao -Trigger $gatilho -Settings $config -Force | Out-Null
Write-Host "ok: tarefa 'FIDE Bot DM comentarios' criada (a cada 15 min)"
