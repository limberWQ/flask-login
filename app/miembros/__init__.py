from flask import Blueprint

bp_miembros = Blueprint("bp_miembros", __name__, url_prefix="/miembros")


from app.miembros import routes

