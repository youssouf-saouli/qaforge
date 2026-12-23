@echo off
REM One command: create venv, install, run tests + load test, open reports.
cd /d "%~dp0"
python -m venv .venv || (echo Python 3.10+ is required: https://www.python.org/downloads/ & pause & exit /b 1)
call .venv\Scripts\activate.bat
pip install -q -r requirements.txt
if exist build rmdir /s /q build
mkdir build
del /q docs\locust-report.html 2>nul
pytest --html=docs\pytest-report.html --self-contained-html --cov=app --cov-report=html:docs\coverage --cov-report=term --cov-report=json:build\coverage.json --junitxml=build\junit.xml
start "articles-api" /min python -m app.api
timeout /t 3 >nul
locust -f load\locustfile.py --host=http://127.0.0.1:8000 --headless -u 20 -r 5 -t 20s --html docs\locust-report.html
taskkill /fi "WINDOWTITLE eq articles-api*" /f >nul 2>&1
python scripts\mobile_reports.py
python scripts\build_summary.py || (pause & exit /b 1)
start "" docs\index.html
pause
