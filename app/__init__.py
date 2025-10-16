"""
The flask application package.
"""

# app/__init__.py
from flask import Flask
from flask_cors import CORS
import logging
import os
from config import get_config


def create_app(config_env='development'):
    """Application factory"""
    app = Flask(__name__)
    # Load configuration
    config = get_config(config_env)
    app.config.from_object(config)
    # Create necessary directories
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['DOWNLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['MODEL_CACHE_DIR'], exist_ok=True)
    # Setup logging
    setup_logging(app)
    # Enable CORS
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    # Register blueprints
    from app.routes import translation_bp
    app.register_blueprint(translation_bp, url_prefix='/api')
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return {'error': 'Endpoint not found'}, 404
    @app.errorhandler(500)
    def internal_error(error):
        return {'error': 'Internal server error'}, 500
    @app.errorhandler(413)
    def request_entity_too_large(error):
        return {'error': 'File too large'}, 413
    return app


def setup_logging(app):
    """Configure logging"""
    log_dir = 'logs'
    os.makedirs(log_dir, exist_ok=True)
    logging.basicConfig(
        level=getattr(logging, app.config.get('LOG_LEVEL', 'INFO')),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(os.path.join(log_dir, 'app.log')),
            logging.StreamHandler()
        ]
    )
