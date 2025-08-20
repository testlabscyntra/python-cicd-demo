#!/usr/bin/env python3
"""
Main application module
"""
import logging
from flask import Flask, jsonify
from .config import get_config
from .utils import get_environment_info, setup_logging

# Get configuration
config = get_config()

# Setup logging
setup_logging(config.LOG_LEVEL, config.LOG_FORMAT)
logger = logging.getLogger(__name__)

def create_app():
    """Application factory"""
    app = Flask(__name__)
    
    # Validate configuration
    config.validate_config()
    
    # Configure Flask app
    app.config['DEBUG'] = config.DEBUG
    app.config['SECRET_KEY'] = config.SECRET_KEY
    
    logger.info(f"Starting {config.APP_NAME} v{config.VERSION} in {config.ENVIRONMENT} mode")
    
    @app.route('/')
    def home():
        """Home endpoint"""
        return jsonify({
            "message": f"Welcome to {config.APP_NAME}",
            "environment": get_environment_info(),
            "status": "healthy",
            "version": config.VERSION,
            "branch": "stage"  # This will be updated in each branch
        })

    @app.route('/health')
    def health_check():
        """Health check endpoint"""
        return jsonify({
            "status": "healthy",
            "environment": config.ENVIRONMENT,
            "timestamp": get_environment_info()['timestamp']
        })

    @app.route('/version')
    def version():
        """Version endpoint"""
        return jsonify({
            "version": config.VERSION,
            "branch": config.BUILD_BRANCH,
            "build": config.BUILD_NUMBER,
            "build_id": config.BUILD_ID,
            "app_name": config.APP_NAME
        })

    return app

# Create the Flask application
app = create_app()

if __name__ == '__main__':
    config = get_config()
    app.run(
        host=config.HOST, 
        port=config.PORT, 
        debug=config.DEBUG
    )