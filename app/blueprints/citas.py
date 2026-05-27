from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Cita, Medico, Paciente

bp = Blueprint('citas', __name__, url_prefix='/citas')

# Listar citas
@bp.route('/')
def listar():
    citas = Cita.query.all()
    return render_template('citas/lista.html', citas=citas)

# Crear cita
@bp.route('/crear', methods=['GET', 'POST'])
def crear():
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    
    if request.method == 'POST':
        fecha = request.form['fecha']
        hora = request.form['hora']
        medico_id = request.form['medico_id']
        paciente_id = request.form['paciente_id']
        
        nueva_cita = Cita(
            fecha=fecha,
            hora=hora,
            medico_id=medico_id,
            paciente_id=paciente_id
        )
        db.session.add(nueva_cita)
        db.session.commit()
        
        return redirect(url_for('citas.listar'))
    
    return render_template('citas/crear.html', medicos=medicos, pacientes=pacientes)

# Editar cita
@bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    cita = Cita.query.get_or_404(id)
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    
    if request.method == 'POST':
        cita.fecha = request.form['fecha']
        cita.hora = request.form['hora']
        cita.medico_id = request.form['medico_id']
        cita.paciente_id = request.form['paciente_id']
        db.session.commit()
        
        return redirect(url_for('citas.listar'))
    
    return render_template('citas/editar.html', cita=cita, medicos=medicos, pacientes=pacientes)

# Eliminar cita
@bp.route('/eliminar/<int:id>')
def eliminar(id):
    cita = Cita.query.get_or_404(id)
    db.session.delete(cita)
    db.session.commit()
    
    return redirect(url_for('citas.listar'))