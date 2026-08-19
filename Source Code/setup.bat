@echo off
echo Setting up Drug Analyzer Django Project on Windows...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

REM Install requirements
echo Installing Python dependencies...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

REM Run migrations
echo Running database migrations...
python manage.py migrate
if errorlevel 1 (
    echo Error: Failed to run migrations
    pause
    exit /b 1
)

REM Create superuser
echo Creating superuser account...
python manage.py shell -c "from django.contrib.auth.models import User; User.objects.create_superuser('admin', 'admin@example.com', 'admin123')" 2>nul

echo.
echo Setup completed successfully!
echo.
echo To run the project:
echo 1. Run: python manage.py runserver
echo 2. Open browser to: http://127.0.0.1:8000
echo 3. Login with username: admin, password: admin123
echo.
pause
