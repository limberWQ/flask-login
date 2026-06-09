from flask import render_template, request, redirect, url_for, flash
from flask_login import login_required

from app.extensions import db
from app.models import Miembro
from app.miembros import bp_miembros

@bp_miembros.route("/")
@login_required
def index():
    miembros = Miembro.query.all()
    return render_template("miembros/index.html", miembros = miembros)

@bp_miembros.route("/create", methods = ['GET','POST'])
@login_required
def create():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        
        miembro = Miembro(nombre = nombre, email = email)
        db.session.add(miembro)
        db.session.commit()
        flash("Miembro registrado", "success")
        
        return redirect(url_for("bp_miembros.index"))
    return render_template("miembros/create.html")

@bp_miembros.route("/edit/<int:id>", methods=['GET', 'POST'])
@login_required
def edit(id):
    miembro = Miembro.query.filter_by(id=id).first()
    if request.method == "POST":
        miembro.nombre = request.form['nombre']
        miembro.email = request.form['email']
        
        db.session.commit()
        flash("Miembro actualizado", "success")
        return redirect(url_for('bp_miembros.index'))
    else: 
        return render_template("miembros/edit.html", miembro = miembro) 
    
@bp_miembros.route("/delete/<int:id>")
def delete(id):
    miembro = Miembro.query.filter_by(id=id).first()
    db.session.delete(miembro)
    db.session.commit()
    return redirect(url_for('bp_miembros.index'))