from flask import Flask
from interfaces.alumno_controller import create_alumno_routes
from interfaces.profesor_controller import create_profesor_routes
from use_cases.alumno_use_cases import AlumnoUseCases
from use_cases.profesor_use_cases import ProfesorUseCases
from database import get_db

def create_app():
    app = Flask(__name__)
    
    db= next(get_db())
        
        
    app.register_blueprint(create_alumno_routes())
    app.register_blueprint(create_profesor_routes())

    return app
