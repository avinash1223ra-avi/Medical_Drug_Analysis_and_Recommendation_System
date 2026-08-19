@echo off
echo Starting Drug Analyzer Django Project...
echo.

REM Check if setup has been run
if not exist "db.sqlite3" (
    echo Running setup first...
    call setup.bat
    if errorlevel 1 (
        echo Setup failed. Please check the error messages above.
        pause
        exit /b 1
    )
)

echo Starting Django development server...
echo.
echo The application will be available at: http://127.0.0.1:8000
echo Default login: admin / admin123
echo.
echo Press Ctrl+C to stop the server
echo.

python manage.py runserver
