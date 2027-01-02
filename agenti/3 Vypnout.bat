@echo off
chcp 65001 >nul
schtasks /end /tn "MFMP agenti" >nul 2>nul
schtasks /delete /f /tn "MFMP agenti"
echo Otevrene obchody v MT5 to nezavre, zkontroluj je.
pause
