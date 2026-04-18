from flask import Flask

from app.errors import register_error_handlers
from app.routes import api


def create_app(config: dict | None = None) -> Flask:
    """Create and configure the Flask application instance."""
    app = Flask(__name__)

    app.config.update(
        JSON_SORT_KEYS=False,
        TESTING=False,
    )

    if config:
        app.config.update(config)

    app.register_blueprint(api)
    register_error_handlers(app)

    return app
