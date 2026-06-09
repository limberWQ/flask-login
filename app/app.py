from flask import Flask
from flask_migrate import Migrate
from app.extensions import db, bcrypt, login_manager
from app.models import User

migrate = Migrate()

def create_app():
    app = Flask(__name__)
    
    app.config.from_object("app.config.Config")
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    
    migrate.init_app(app,db)
    
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # importacion de blueprint
    from app.main import bp_main
    from app.auth import bp_auth
    from app.miembros import bp_miembros
    from app.tareas import bp_tareas
    # registro de blueprint
    app.register_blueprint(bp_main)
    app.register_blueprint(bp_auth)
    app.register_blueprint(bp_miembros)
    app.register_blueprint(bp_tareas)
    
    with app.app_context():
        db.create_all()
    return app

