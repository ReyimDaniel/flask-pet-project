from flask import Flask
from flasgger import Swagger
from app.controllers.user_controller import bp
from app.core.db import Base, engine


def create_app():
    app = Flask(__name__)

    Swagger(app)

    Base.metadata.create_all(bind=engine)

    app.register_blueprint(bp)
    return app
