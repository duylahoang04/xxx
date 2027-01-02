@echo off
chcp 65001 >nul
cd /d "%~dp0"
where pyw >nul 2>nul || (echo Chybi Python. Nainstaluj ho z python.org a spust me znovu. & pause & exit /b 1)
schtasks /create /f /tn "MFMP agenti" /sc weekly /d MON,TUE,WED,THU,FRI /st 14:05 /ri 15 /du 0008:30 /tr "pyw -3 \"%~dp0spust.py\""
if errorlevel 1 (echo Nepovedlo se.) else (echo Hotovo: agenti se po-pa odpoledne sami spusti, kdyz je pocitac zapnuty.)
pause
