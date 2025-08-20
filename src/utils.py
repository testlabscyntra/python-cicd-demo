"""
Utility functions for the application
"""
import os
import logging
import datetime
from pathlib import Path

def get_environment_info():
    """Get current environment information"""
    return {
        "name": os.getenv('ENVIRONMENT', 'development'),
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "hostname": os.getenv('HOSTNAME', 'localhost'),
        "python_version": f"{os.sys.version_info.major}.{os.sys.version_info.minor}.{os.sys.version_info.micro}"
    }

def setup_logging(log_level='INFO', log_format=None):
    """Setup application logging"""
    if log_format is None:
        log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # Create logs directory if it doesn't exist
    logs_dir = Path('logs')
    logs_dir.mkdir(exist_ok=True)
    
    # Configure logging
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format=log_format,
        handlers=[
            logging.StreamHandler(),  # Console output
            logging.FileHandler(logs_dir / 'app.log')  # File output
        ]
    )
    
    # Set specific loggers
    logging.getLogger('werkzeug').setLevel(logging.WARNING)  # Reduce Flask noise
    
    return logging.getLogger(__name__)

def validate_environment():
    """Validate environment setup"""
    required_env_vars = [
        'ENVIRONMENT',
        'APP_NAME'
    ]
    
    missing_vars = []
    for var in required_env_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        raise EnvironmentError(f"Missing required environment variables: {missing_vars}")
    
    return True