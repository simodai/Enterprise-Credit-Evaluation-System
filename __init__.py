import os
import mimetypes
from flask import Flask
from flask_cors import CORS
from config import config


def create_app(config_name=None):
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
    
    app = Flask(__name__)
    app.config.from_object(config.get(config_name, config['default']))
    
    CORS(app, supports_credentials=True)
    
    from models import db
    db.init_app(app)
    
    from routes import register_blueprints
    register_blueprints(app)
    
    with app.app_context():
        db.create_all()
    
    _ensure_directories(app)
    
    return app


def _ensure_directories(app):
    folders = [
        app.config.get('UPLOAD_FOLDER', 'uploads'),
        app.config.get('PROCESSED_FOLDER', 'process_files'),
        app.config.get('SAVED_RESULTS', 'saved_results')
    ]
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
