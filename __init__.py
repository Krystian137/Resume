import os

from flask import Flask, request, session
from flask_babel import Babel


def get_locale():
    return session.get("lang", request.accept_languages.best_match(["en", "pl"]))


def create_app(test_config: dict | None = None):
    app = Flask(__name__)

    app.secret_key = os.environ.get("SECRET_KEY", "dev-resume-secret-key")
    app.config["BABEL_DEFAULT_LOCALE"] = "en"
    app.config["BABEL_SUPPORTED_LOCALES"] = ["en", "pl"]

    if test_config:
        app.config.update(test_config)

    Babel(app, locale_selector=get_locale)

    @app.context_processor
    def inject_locale():
        return {"current_lang": get_locale() or "en"}

    from routes import main
    app.register_blueprint(main)

    return app
