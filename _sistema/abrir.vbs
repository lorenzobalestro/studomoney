' Atualiza a lista de videos e abre o Organizador numa janela propria (Edge em modo app).
Set fso = CreateObject("Scripting.FileSystemObject")
pasta = fso.GetParentFolderName(WScript.ScriptFullName)
Set sh = CreateObject("WScript.Shell")
sh.Run "python """ & pasta & "\gerar_app.py""", 0, True
html = fso.GetParentFolderName(pasta) & "\Organizador.html"
url = "file:///" & Replace(Replace(html, "\", "/"), " ", "%20")
edge = sh.ExpandEnvironmentStrings("%ProgramFiles(x86)%") & "\Microsoft\Edge\Application\msedge.exe"
If Not fso.FileExists(edge) Then edge = sh.ExpandEnvironmentStrings("%ProgramFiles%") & "\Microsoft\Edge\Application\msedge.exe"
sh.Run """" & edge & """ --app=""" & url & """ --window-size=1400,900", 1, False
