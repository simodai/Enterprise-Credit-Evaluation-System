from .main import main_bp
from .auth import auth_bp
from .upload import upload_bp
from .evaluation import evaluation_bp

def register_blueprints(app):
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(upload_bp, url_prefix='/upload')
    app.register_blueprint(evaluation_bp, url_prefix='/evaluation')
