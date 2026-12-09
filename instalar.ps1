# Instala o studomoney (Estudio de Recortes / FIDE Stu) neste PC: programas, app, celular, bot de DM e o chat do Claude.
# Rode na pasta do repositorio:  powershell -ExecutionPolicy Bypass -File .\instalar.ps1
# Pode rodar de novo quantas vezes quiser: o que ja esta instalado e pulado.
$ErrorActionPreference = "Continue"
$raiz = (Resolve-Path $PSScriptRoot).Path

function Passo($t) { Write-Host ""; Write-Host "== $t" -ForegroundColor Cyan }
function Atualizar-Path {
    $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")
}
function Tem($cmd) { [bool](Get-Command $cmd -ErrorAction SilentlyContinue) }
function Winget($id, $cmd) {
    if ($cmd -and (Tem $cmd)) { Write-Host "ok: $cmd ja instalado"; return }
    Write-Host "instalando $id ..."
    winget install --id $id -e --silent --accept-source-agreements --accept-package-agreements --disable-interactivity | Out-Null
    Atualizar-Path
}

# 1) Programas
Passo "Programas (winget)"
if (-not (Tem "winget")) { Write-Warning "winget nao encontrado. Atualize o 'App Installer' pela Microsoft Store e rode de novo."; exit 1 }
Winget "Git.Git" "git"
Winget "Python.Python.3.13" "python"
Winget "OpenJS.NodeJS.LTS" "npm"
Winget "Gyan.FFmpeg" "ffmpeg"
Winget "Genymobile.scrcpy" "scrcpy"   # espelho do celular (traz o adb junto)
$chrome = @("$env:ProgramFiles\Google\Chrome\Application\chrome.exe", "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe", "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe") | Where-Object { Test-Path $_ }
if (-not $chrome) { Winget "Google.Chrome" $null }   # contas do Instagram e bot de DM

Passo "Bibliotecas do Python"
python -m pip install --quiet --upgrade pillow numpy playwright psutil

# 2) Claude Code (o chat do app usa ele)
Passo "Claude Code"
if (-not (Tem "claude")) {
    npm install -g @anthropic-ai/claude-code
    Atualizar-Path
}
$status = claude auth status --json 2>$null | ConvertFrom-Json -ErrorAction SilentlyContinue
if ($status -and $status.loggedIn) {
    Write-Host "ok: Claude conectado como $($status.email)"
} else {
    Write-Host "Abrindo o login do Claude: entre com a SUA conta no navegador." -ForegroundColor Yellow
    claude auth login --claudeai
}

# 3) Chat do app: cada PC comeca com o chat vazio (o app cria chat.json sozinho).
#    Pastas de midia que o app usa e que o git nao guarda vazias
foreach ($p in "Para aprovar", "Para postar", "Perfis", "_arquivo") { New-Item -ItemType Directory -Force (Join-Path $raiz $p) | Out-Null }

#    Contas do Instagram deste PC (fora do git): comeca do modelo
$contas = Join-Path $raiz "_sistema\contas.json"
if (-not (Test-Path $contas)) { Copy-Item (Join-Path $raiz "_sistema\contas.exemplo.json") $contas }

# 4) Janela do app (Electron), fora do OneDrive
Passo "Janela do app (Electron)"
$eletron = Join-Path $env:LOCALAPPDATA "EstudioRecortes\electron"
$exe = Join-Path $eletron "node_modules\electron\dist\electron.exe"
if (-not (Test-Path $exe) -and (Tem "npm")) {
    New-Item -ItemType Directory -Force $eletron | Out-Null
    Push-Location $eletron; npm init -y | Out-Null; npm i electron --no-audit --no-fund; Pop-Location
}

# 5) Atalhos na Area de Trabalho
Passo "Atalhos"
$estudio = Join-Path $raiz "_sistema\estudio"
$mesa = [Environment]::GetFolderPath("Desktop")
$sh = New-Object -ComObject WScript.Shell
$s = $sh.CreateShortcut((Join-Path $mesa "studomoney.lnk"))
if (Test-Path $exe) { $s.TargetPath = $exe; $s.Arguments = "`"$estudio\app`"" }
else { $s.TargetPath = (Get-Command pythonw -ErrorAction SilentlyContinue).Source; $s.Arguments = "`"$estudio\Estudio.pyw`"" }
$s.WorkingDirectory = $estudio; $s.IconLocation = "$estudio\icone.ico,0"; $s.Save()
$scr = (Get-Command scrcpy -ErrorAction SilentlyContinue).Source
if (-not $scr) { $scr = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages" -Recurse -Filter scrcpy.exe -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty FullName }
if ($scr) {
    $c = $sh.CreateShortcut((Join-Path $mesa "Celular.lnk"))
    $c.TargetPath = $scr; $c.Arguments = "--stay-awake --window-title Celular"; $c.WorkingDirectory = (Split-Path $scr); $c.Save()
}
Write-Host "ok: atalhos 'studomoney' e 'Celular' na Area de Trabalho"

# 6) Conferencia
Passo "Conferencia"
foreach ($cmd in "git", "python", "npm", "ffmpeg", "ffprobe", "scrcpy", "adb", "claude") {
    if (Tem $cmd) { Write-Host "ok: $cmd" } else { Write-Warning "falta: $cmd (feche e abra o PowerShell e rode de novo)" }
}
$fontes = Get-ChildItem (Join-Path $raiz "_sistema\fontes") -Filter *.otf -ErrorAction SilentlyContinue
if (-not $fontes) { Write-Warning "faltam as fontes SF Pro em _sistema\fontes (veja o README, passo 4)" }
Write-Host ""
Write-Host "Pronto. Abra pelo atalho 'studomoney'." -ForegroundColor Green
