from flask_login import UserMixin
from app.extensions import db


class User(db.Model, UserMixin):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="user")

    def get_id(self):
        return str(self.id)


class Miembro(db.Model):
    __tablename__ = "miembros"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f"<Miembro {self.nombre}>"


class Tarea(db.Model):
    __tablename__ = "tareas"

    id = db.Column(db.Integer, primary_key=True)
    descripcion = db.Column(db.String(2000), nullable=False)
    completado = db.Column(db.Boolean, nullable=False, default=False)

    def __repr__(self):
        return f"<Tarea {self.descripcion}>"