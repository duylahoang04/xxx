@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul || (echo Chybi Python. Nainstaluj ho z python.org a spust me znovu. & pause & exit /b 1)
py -3 -m pip install MetaTrader5
pause
