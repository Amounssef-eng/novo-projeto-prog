# Cria um atalho no menu de Inicialização do Windows para abrir a agenda
# Execute este script uma vez para ativar a inicialização automática.

$target = "d:\Nova pasta\novo projeto prog\abrir_agenda.bat"
$startup = Join-Path $env:APPDATA "Microsoft\Windows\Start Menu\Programs\Startup"
$shortcutPath = Join-Path $startup "Agenda Interativa.lnk"

$wsh = New-Object -ComObject WScript.Shell
$sc = $wsh.CreateShortcut($shortcutPath)
$sc.TargetPath = $target
$sc.WorkingDirectory = "d:\Nova pasta\novo projeto prog"
$sc.WindowStyle = 1
$icon = Resolve-Path -Path "d:\Nova pasta\novo projeto prog\agenda.ico"
$sc.IconLocation = "$($icon.Path),0"
$sc.Save()

Write-Host "Atalho criado em: $shortcutPath" -ForegroundColor Green
