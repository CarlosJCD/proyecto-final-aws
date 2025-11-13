from flask import Flask
from interfaces.alumno_controller import create_alumno_routes
from interfaces.profesor_controller import create_profesor_routes
from use_cases.alumno_use_cases import AlumnoUseCases
from use_cases.profesor_use_cases import ProfesorUseCases

def create_app():
    app = Flask(__name__)
    alumno_uc = AlumnoUseCases()
    profesor_uc = ProfesorUseCases()

    app.register_blueprint(create_alumno_routes(alumno_uc))
    app.register_blueprint(create_profesor_routes(profesor_uc))

    return app
