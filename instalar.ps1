# Instala o studomoney (Estudio de Recortes) neste PC e importa as conversas do Claude.
# Rode na pasta do repositorio:  powershell -ExecutionPolicy Bypass -File .\instalar.ps1
$ErrorActionPreference = "Stop"
$raiz = (Resolve-Path $PSScriptRoot).Path

# 1) Conversas do Claude Code -> ~/.claude/projects/<pasta do projeto codificada>
#    O Claude Code guarda as conversas numa pasta com o caminho do projeto, trocando
#    todo caractere que nao e letra/numero por "-".
$codificado = [regex]::Replace($raiz, '[^A-Za-z0-9]', '-')
$destino = Join-Path $env:USERPROFILE ".claude\projects\$codificado"
New-Item -ItemType Directory -Force $destino | Out-Null
Copy-Item (Join-Path $raiz "chats\claude-code\*.jsonl") $destino -Force
Write-Host "Conversas copiadas para $destino"

# 2) Chat de dentro do app (botao Claude) -> continua a mesma conversa
$chatApp = Join-Path $raiz "_sistema\estudio\chat.json"
if (-not (Test-Path $chatApp)) {
    Copy-Item (Join-Path $raiz "chats\app\chat.json") $chatApp
    Write-Host "Chat do app restaurado"
}

# 3) Dependencias
python -m pip install --quiet pillow
foreach ($cmd in "python", "ffmpeg", "claude", "npm") {
    if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) { Write-Warning "Falta instalar: $cmd" }
}

# 4) Janela do app (Electron) fora do OneDrive, igual ao PC original
$eletron = Join-Path $env:LOCALAPPDATA "EstudioRecortes\electron"
$exe = Join-Path $eletron "node_modules\electron\dist\electron.exe"
if ((Get-Command npm -ErrorAction SilentlyContinue) -and -not (Test-Path $exe)) {
    New-Item -ItemType Directory -Force $eletron | Out-Null
    Push-Location $eletron; npm init -y | Out-Null; npm i electron --no-audit --no-fund; Pop-Location
}

# 5) Atalho "studomoney" na Area de Trabalho
$estudio = Join-Path $raiz "_sistema\estudio"
$atalho = Join-Path ([Environment]::GetFolderPath("Desktop")) "studomoney.lnk"
$s = (New-Object -ComObject WScript.Shell).CreateShortcut($atalho)
if (Test-Path $exe) {
    $s.TargetPath = $exe; $s.Arguments = "`"$estudio\app`""
} else {
    # sem Electron: abre numa janela do Edge
    $s.TargetPath = (Get-Command pythonw -ErrorAction SilentlyContinue).Source; $s.Arguments = "`"$estudio\Estudio.pyw`""
}
$s.WorkingDirectory = $estudio; $s.IconLocation = "$estudio\icone.ico,0"; $s.Save()
Write-Host "Atalho criado: $atalho"
