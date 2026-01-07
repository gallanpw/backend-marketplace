from flask import Flask
from app.routes.users import users_bp

def create_app():
    """Create and configure Flask app"""
    app = Flask(__name__)
    
    # Register blueprints
    app.register_blueprint(users_bp)
    
    return app