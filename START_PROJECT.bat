@echo off
setlocal
cd /d "%~dp0"
python -m compileall -q main.py inventory.py database.py validation.py calculations.py reports.py tests
if errorlevel 1 goto failed
python -m unittest discover -s tests -v
if errorlevel 1 goto failed
python -m streamlit --version
if errorlevel 1 goto missing
python -m streamlit run main.py
if errorlevel 1 goto failed
exit /b 0
:missing
echo Streamlit is missing from this Python installation. Install requirements.txt using python -m pip install -r requirements.txt
pause
exit /b 1
:failed
echo A check failed. See the error above. Do not publish yet.
pause
exit /b 1
