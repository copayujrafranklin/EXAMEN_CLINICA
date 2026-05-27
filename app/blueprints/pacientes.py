from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Paciente

bp = Blueprint('pacientes', __name__, url_prefix='/pacientes')

# Listar pacientes
@bp.route('/')
def listar():
    pacientes = Paciente.query.all()
    return render_template('pacientes/lista.html', pacientes=pacientes)

# Crear paciente
@bp.route('/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        
        nuevo_paciente = Paciente(nombre=nombre, telefono=telefono)
        db.session.add(nuevo_paciente)
        db.session.commit()
        
        return redirect(url_for('pacientes.listar'))
    
    return render_template('pacientes/crear.html')

# Editar paciente
@bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    paciente = Paciente.query.get_or_404(id)
    
    if request.method == 'POST':
        paciente.nombre = request.form['nombre']
        paciente.telefono = request.form['telefono']
        db.session.commit()
        
        return redirect(url_for('pacientes.listar'))
    
    return render_template('pacientes/editar.html', paciente=paciente)

# Eliminar paciente
@bp.route('/eliminar/<int:id>')
def eliminar(id):
    paciente = Paciente.query.get_or_404(id)
    db.session.delete(paciente)
    db.session.commit()
    
    return redirect(url_for('pacientes.listar'))