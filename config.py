import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your_default_secret_key'
    CSV_FILE_PATH = os.path.join(os.path.dirname(__file__), 'data', 'user_data.csv')
    DEBUG = True  # Set to False in production
    SESSION_COOKIE_SECURE = True  # Use secure cookies in production
    SESSION_COOKIE_HTTPONLY = True  # Prevent JavaScript access to session cookies
    SESSION_PERMANENT = False  # Session will expire when the browser is closed
    # Add any other configuration settings as needed