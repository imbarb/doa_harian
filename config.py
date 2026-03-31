import os

class Config:
    # Mengambil base directory aplikasi
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    
    # Konfigurasi Database (Ganti sesuai DB yang Anda gunakan)
    # Contoh untuk MySQL: mysql+pymysql://user:password@host/dbname
    # Contoh untuk SQLite (lebih mudah untuk testing): sqlite:///app.db
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'mysql+pymysql://root:Ict34003@localhost/db_doa')
    
    # Menonaktifkan modifikasi tracking untuk menghemat memori
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Secret Key untuk keamanan session/token (Opsional tapi disarankan)
    SECRET_KEY = os.getenv('SECRET_KEY', 'kode-rahasia-anda-disini')

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False
