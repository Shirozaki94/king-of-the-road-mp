@echo off
cd /d "%~dp0"
py -3 tools\log_transfer.py download
if errorlevel 9009 echo Lipseste Python. Instaleaza-l de pe python.org.
echo.
pause
