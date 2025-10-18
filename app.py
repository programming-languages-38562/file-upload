import os
import logging
from flask import Flask
from config import Config
from extensions import db  # db is now imported from extensions.py
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)

    # Logging setup
    os.makedirs(app.config['LOG_FOLDER'], exist_ok=True)
    logging.basicConfig(
        filename=f"{app.config['LOG_FOLDER']}/app.log",
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(message)s'
    )

    # Register blueprints
    from controllers.file_controller import file_bp
    app.register_blueprint(file_bp)

    # Create database tables
    with app.app_context():
        db.create_all()

    return app

# Run the app
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
