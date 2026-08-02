# Create a Desktop shortcut to abrir_agenda.bat
# Run this script once to place the shortcut on the current user's Desktop.

$target = Resolve-Path -Path "d:\Nova pasta\novo projeto prog\abrir_agenda.bat"
$desktop = [Environment]::GetFolderPath('Desktop')
$shortcutPath = Join-Path $desktop "Agenda Interativa.lnk"

$wsh = New-Object -ComObject WScript.Shell
$sc = $wsh.CreateShortcut($shortcutPath)
$sc.TargetPath = $target.Path
$sc.WorkingDirectory = "d:\Nova pasta\novo projeto prog"
$sc.WindowStyle = 1
$icon = Resolve-Path -Path "d:\Nova pasta\novo projeto prog\agenda.ico"
$sc.IconLocation = "$($icon.Path),0"
$sc.Save()

Write-Host "Atalho criado em: $shortcutPath" -ForegroundColor Green
