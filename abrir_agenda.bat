@echo off
chcp 65001 >nul
cd /d "d:\Nova pasta\novo projeto prog"

where py >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    start http://127.0.0.1:5000
    py app.py
) else (
    where python >nul 2>nul
    if %ERRORLEVEL% EQU 0 (
        start http://127.0.0.1:5000
        python app.py
    ) else (
        echo Python nao encontrado.
        echo Instale o Python e tente novamente.
        pause
        exit /b 1
    )
)

pause
