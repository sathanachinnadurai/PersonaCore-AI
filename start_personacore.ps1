$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

if (Test-Path ".\.venv\Scripts\python.exe") {
    $pyExe = ".\.venv\Scripts\python.exe"
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    $pyExe = "py"
} else {
    $pyExe = "python"
}

Write-Host "Starting PersonaCore AI using $pyExe ..." -ForegroundColor Cyan
if ($pyExe -eq "py") {
    & py -3 server.py
} else {
    & $pyExe server.py
}
