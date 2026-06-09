from flask import render_template, request, redirect, url_for, flash
from flask_login import login_required

from app.extensions import db
from app.models import Tarea
from app.tareas import bp_tareas


@bp_tareas.route("/")
@login_required
def index():
    tareas = Tarea.query.all()
    return render_template("tareas/index.html",tareas = tareas)

@bp_tareas.route("/create", methods = ['GET','POST'])
@login_required
def create():
    if request.method == 'GET':
        return render_template('tareas/create.html')
    elif request.method == 'POST':
        descripcion = request.form.get('descripcion')
        completado= True if 'completado' in request.form.keys() else False
        
        tarea = Tarea(descripcion=descripcion, completado=completado)  
    
        db.session.add(tarea)
        db.session.commit()
        return redirect(url_for('bp_tareas.index'))

@bp_tareas.route('/delete/<int:id>')
def delete(id):
    tarea  = Tarea.query.filter_by(id=id).first()
    
    db.session.delete(tarea)
    db.session.commit()
    
    return redirect(url_for('bp_tareas.index'))



@bp_tareas.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    tarea  = Tarea.query.filter_by(id=id).first()

    if request.method == 'GET':
        return render_template('tareas/edit.html', tarea=tarea)
    else:
        tarea.descripcion = request.form.get('descripcion')
        tarea.completado = True if 'completado' in request.form.keys() else False

        db.session.commit()

        return redirect(url_for('bp_tareas.index'))