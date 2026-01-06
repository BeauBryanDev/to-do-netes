import os

DB_FILE_PATH =  os.path.join(
    
    os.path.dirname(__file__),
    "notes.sqlite"
)


class Config :
    
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{DB_FILE_PATH}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "your_secret_key_here"  # Replace with a secure key in production
    DEBUG = True
    TESTING = False
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
    PERMANENT_SESSION_LIFETIME = 86400  # 1 day in seconds
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB limit for file uploads
    JSON_SORT_KEYS = False
    TEMPLATES_AUTO_RELOAD = True
    STATIC_FOLDER = 'static'
    TEMPLATES_FOLDER = 'templates'
    LOGGING_LEVEL = 'DEBUG'  # Set logging level        
    
    
class TestConfig : 
    
    SQLALCHEMY_DATABASE_URI = "sqlite:///testnote.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "no_a_real_secret_just_4_test"
    TESTING = True 
    
    