from flask import Blueprint, jsonify, request
from sqlalchemy.orm import Session
from database import get_db
from use_cases.profesor_use_cases import ProfesorUseCases

def create_profesor_routes():
    bp = Blueprint("profesores", __name__)

    # Obtiene una sesión de base de datos por request
    def get_use_case():
        db: Session = next(get_db())
        return ProfesorUseCases(db)

    @bp.route("/profesores", methods=["GET"])
    def listar():
        service = get_use_case()
        return jsonify(service.listar()), 200

    @bp.route("/profesores/<int:id>", methods=["GET"])
    def obtener(id):
        service = get_use_case()
        profesor = service.obtener(id)
        if not profesor:
            return jsonify({"error": "Profesor no encontrado"}), 404
        return jsonify(profesor.to_dict()), 200

    @bp.route("/profesores", methods=["POST"])
    def crear():
        service = get_use_case()
        data = request.get_json()
        try:
            profesor = service.crear(data)
            return jsonify(profesor.to_dict()), 201
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

    @bp.route("/profesores/<int:id>", methods=["PUT"])
    def actualizar(id):
        service = get_use_case()
        data = request.get_json()
        try:
            profesor = service.actualizar(id, data)
            if not profesor:
                return jsonify({"error": "Profesor no encontrado"}), 404
            return jsonify(profesor.to_dict()), 200
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

    @bp.route("/profesores/<int:id>", methods=["DELETE"])
    def eliminar(id):
        service = get_use_case()
        eliminado = service.eliminar(id)
        if not eliminado:
            return jsonify({"error": "Profesor no encontrado"}), 404
        return jsonify({"message": "Profesor eliminado"}), 200

    return bp
