# run.py
import os
import sys
from app import create_app
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

if __name__ == '__main__':
    # Determine environment
    env = os.environ.get('FLASK_ENV', 'development')
    
    logger.info(f"Starting Flask Translation Service in {env} mode")
    
    # Create application
    app = create_app(env)
    
    # Run application
    if env == 'production':
        logger.warning("Running in production mode. Use gunicorn in production!")
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=False,
            use_reloader=False
        )
    else:
        app.run(
            host='127.0.0.1',
            port=5000,
            debug=True,
            use_reloader=True
        )

