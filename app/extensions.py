from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

db = SQLAlchemy()


bcrypt = Bcrypt()

login_manager = LoginManager()
#especificar quien va a ser la ruta que administrara la platilla login
login_manager.login_view = "bp_auth.login"
