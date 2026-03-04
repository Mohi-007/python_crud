import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-super-secret-key')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///attendance_db.sqlite3')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
