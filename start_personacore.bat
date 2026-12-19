@echo off
title PersonaCore AI - Local Windows Server
cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" (
    set "PYEXE=.venv\Scripts\python.exe"
) else (
    where py >nul 2>&1
    if %errorlevel%==0 (
        set "PYEXE=py -3"
    ) else (
        set "PYEXE=python"
    )
)

echo Starting PersonaCore AI using %PYEXE% ...
%PYEXE% server.py
pause
