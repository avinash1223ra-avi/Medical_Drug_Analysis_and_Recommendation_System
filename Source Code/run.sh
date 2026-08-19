#!/bin/bash

echo "Starting Drug Analyzer Django Project..."
echo

# Check if setup has been run
if [ ! -f "db.sqlite3" ]; then
    echo "Running setup first..."
    bash setup.sh
    if [ $? -ne 0 ]; then
        echo "Setup failed. Please check the error messages above."
        exit 1
    fi
fi

echo "Starting Django development server..."
echo
echo "The application will be available at: http://127.0.0.1:8000"
echo "Default login: admin / admin123"
echo
echo "Press Ctrl+C to stop the server"
echo

python3 manage.py runserver
