@echo off
echo ========================================
echo AI MediCare Pharmacy - Ngrok Tunnel
echo ========================================
echo.
echo Starting ngrok tunnel on port 8000
echo.
echo Make sure Django server is running first!
echo Run: run_ngrok.bat in another terminal
echo.
echo ========================================
echo.

ngrok http 8000

pause
