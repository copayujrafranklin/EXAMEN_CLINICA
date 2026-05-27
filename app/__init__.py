from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import Config

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)
    
    # Importar modelos
    from app import models
    
    # Registrar Blueprints
    from app.blueprints import medicos, pacientes, citas
    app.register_blueprint(medicos.bp, url_prefix='/medicos')
    app.register_blueprint(pacientes.bp, url_prefix='/pacientes')
    app.register_blueprint(citas.bp, url_prefix='/citas')
    
    # Ruta principal
    @app.route('/')
    def index():
        return render_template('index.html')
    
    return app