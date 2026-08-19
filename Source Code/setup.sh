#!/bin/bash

echo "Setting up Drug Analyzer Django Project on Linux/macOS..."
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.8+ using your package manager"
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "Error: pip3 is not installed"
    echo "Please install pip3 using your package manager"
    exit 1
fi

# Install requirements
echo "Installing Python dependencies..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi

# Run migrations
echo "Running database migrations..."
python3 manage.py migrate
if [ $? -ne 0 ]; then
    echo "Error: Failed to run migrations"
    exit 1
fi

# Create superuser
echo "Creating superuser account..."
python3 manage.py shell -c "from django.contrib.auth.models import User; User.objects.create_superuser('admin', 'admin@example.com', 'admin123')" 2>/dev/null

echo
echo "Setup completed successfully!"
echo
echo "To run the project:"
echo "1. Run: python3 manage.py runserver"
echo "2. Open browser to: http://127.0.0.1:8000"
echo "3. Login with username: admin, password: admin123"
echo
