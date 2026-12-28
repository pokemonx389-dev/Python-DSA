@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -m streamlit run app.py --server.address=127.0.0.1 --server.headless=false
) else (
    where.exe python3.10.exe >nul 2>&1
    if errorlevel 1 (
        python -m streamlit run app.py --server.address=127.0.0.1 --server.headless=false
    ) else (
        python3.10.exe -m streamlit run app.py --server.address=127.0.0.1 --server.headless=false
    )
)
if errorlevel 1 pause
endlocal
