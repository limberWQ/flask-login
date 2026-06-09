from flask import Blueprint

bp_tareas = Blueprint("bp_tareas", __name__, url_prefix="/tareas")

from app.tareas import routes