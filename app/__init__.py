from flask import Flask
from app.routes.AuthRoutes import AuthRoutes
from app.routes.MainRoutes import MainRoutes


def create_app():
    app = Flask(__name__)

    auth_routes = AuthRoutes()
    app.register_blueprint(auth_routes.register())
    main_routes = MainRoutes()
    app.register_blueprint(main_routes.home())

    return app