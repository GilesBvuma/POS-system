# app/__init__.py

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# GLOBAL EXTENSIONS
db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'  # This should match your login route name

def create_app():
    app = Flask(__name__)

    # CONFIGURATION
    app.config['SECRET_KEY'] = 'your secret key here'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pos.db'

    # INITIALIZE EXTENSIONS
    db.init_app(app)
    login_manager.init_app(app)

    # IMPORT MODELS AFTER db INIT
    from .models import User, Product

    # USER LOADER FUNCTION
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # REGISTER BLUEPRINTS
    from .auth import auth
    from .routes import main

    app.register_blueprint(auth)
    app.register_blueprint(main)

    return app


    
