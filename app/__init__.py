from flask import Flask
from app.routes.routes import api_blueprint
from app.core.logger import setup_logger

def create_app():
    app = Flask(__name__)
    setup_logger(app)
    app.register_blueprint(api_blueprint, url_prefix="/api/v1")
    return app
