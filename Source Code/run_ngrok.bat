@echo off
echo ========================================
echo AI MediCare Pharmacy - Ngrok Server
echo ========================================
echo.
echo Starting Django server on 0.0.0.0:8000
echo This allows ngrok to access the server
echo.
echo After server starts, open a NEW terminal and run:
echo   ngrok http 8000
echo.
echo ========================================
echo.

cd /d "%~dp0"
python manage.py runserver 0.0.0.0:8000

pause
