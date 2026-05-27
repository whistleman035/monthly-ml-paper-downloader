@echo off
REM RPA Downloader Setup and Run Script

cd /d "D:\VScode codex工作区\rpa\downloader"

echo ====== Step 1: Checking Python ======
python --version

echo.
echo ====== Step 2: Creating Virtual Environment ======
if not exist ".venv" (
    python -m venv .venv
    echo Virtual environment created.
) else (
    echo Virtual environment already exists.
)

echo.
echo ====== Step 3: Activating Virtual Environment ======
call .venv\Scripts\activate.bat

echo.
echo ====== Step 4: Installing Dependencies ======
pip install --upgrade pip -q
pip install -r requirements.txt -q

echo.
echo ====== Step 5: Installing Playwright Browsers ======
python -m playwright install

echo.
echo ====== Step 6: Running RPA Downloader ======
python main.py

pause
