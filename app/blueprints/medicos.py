from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Medico

bp = Blueprint('medicos', __name__, url_prefix='/medicos')

# Listar médicos
@bp.route('/')
def listar():
    medicos = Medico.query.all()
    return render_template('medicos/lista.html', medicos=medicos)

# Crear médico
@bp.route('/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        nombre = request.form['nombre']
        especialidad = request.form['especialidad']
        
        nuevo_medico = Medico(nombre=nombre, especialidad=especialidad)
        db.session.add(nuevo_medico)
        db.session.commit()
        
        return redirect(url_for('medicos.listar'))
    
    return render_template('medicos/crear.html')

# Editar médico
@bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    medico = Medico.query.get_or_404(id)
    
    if request.method == 'POST':
        medico.nombre = request.form['nombre']
        medico.especialidad = request.form['especialidad']
        db.session.commit()
        
        return redirect(url_for('medicos.listar'))
    
    return render_template('medicos/editar.html', medico=medico)

# Eliminar médico
@bp.route('/eliminar/<int:id>')
def eliminar(id):
    medico = Medico.query.get_or_404(id)
    db.session.delete(medico)
    db.session.commit()
    
    return redirect(url_for('medicos.listar'))