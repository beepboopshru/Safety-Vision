@echo off
REM Safety Vision Launcher
REM Uses the local .venv to run main.py

echo Starting Safety Vision...
".venv\Scripts\python.exe" "main.py"

if %errorlevel% neq 0 (
    echo.
    echo An error occurred. Please check the output above.
    pause
)
