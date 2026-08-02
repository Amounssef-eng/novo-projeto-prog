Ativando inicialização automática (Windows)

Este repositório contém um script PowerShell `create_startup_shortcut.ps1` que cria um atalho na pasta de Inicialização do Windows apontando para o arquivo `abrir_agenda.bat`.

Como usar:

1. Abra o PowerShell como seu usuário (não é necessário administrador).
2. Navegue até a pasta do projeto:

```powershell
cd "d:\Nova pasta\novo projeto prog"
```

3. Execute o script (se a execução estiver bloqueada, o comando abaixo usa bypass temporário):

```powershell
powershell -ExecutionPolicy Bypass -File .\create_startup_shortcut.ps1
```

4. Após isso, quando você reiniciar o Windows, o atalho será executado e iniciará a agenda automaticamente.

Observações:
- O script cria o arquivo `Agenda Interativa.lnk` em `%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup`.
- Se você preferir remover o atalho, apague o arquivo `Agenda Interativa.lnk` dessa pasta.
