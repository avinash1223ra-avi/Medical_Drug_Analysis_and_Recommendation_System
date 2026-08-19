import os
import sys
import subprocess

def main():
    """Main setup function"""
    print("Setting up Drug Analyzer Django Project...")
    
    # Install requirements
    print("Installing Python dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
    except subprocess.CalledProcessError:
        print("Error: Failed to install dependencies")
        return False
    
    # Run migrations
    print("Running database migrations...")
    try:
        subprocess.run([sys.executable, "manage.py", "migrate"], check=True)
    except subprocess.CalledProcessError:
        print("Error: Failed to run migrations")
        return False
    
    # Create superuser (optional)
    print("Creating superuser...")
    try:
        subprocess.run([sys.executable, "manage.py", "shell", "-c", 
                      "from django.contrib.auth.models import User; "
                      "User.objects.create_superuser('admin', 'admin@example.com', 'admin123')"], 
                      check=True)
    except subprocess.CalledProcessError:
        print("Warning: Failed to create superuser (may already exist)")
    
    print("Setup completed successfully!")
    print("Run 'python manage.py runserver' to start the development server")
    return True

if __name__ == "__main__":
    main()
