from flask import Flask
from app.models import db
from app.routes.prayer_routes import prayer_bp
from config import Config # Import class Config

def create_app():
    app = Flask(__name__)
    
    # Mengambil konfigurasi dari class Config
    app.config.from_object(Config)
    
    db.init_app(app)

    # Register Blueprint
    app.register_blueprint(prayer_bp)

    return app
