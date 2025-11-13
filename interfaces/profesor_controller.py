from flask import Blueprint, jsonify, request

def create_profesor_routes(use_cases):
    bp = Blueprint("profesores", __name__)

    @bp.route("/profesores", methods=["GET"])
    def listar():
        return jsonify(use_cases.listar()), 200

    @bp.route("/profesores/<int:id>", methods=["GET"])
    def obtener(id):
        profesor = use_cases.obtener(id)
        if not profesor:
            return jsonify({"error": "Profesor no encontrado"}), 404
        return jsonify(profesor.to_dict()), 200

    @bp.route("/profesores", methods=["POST"])
    def crear():
        data = request.get_json()
        try:
            profesor = use_cases.crear(data)
            return jsonify(profesor.to_dict()), 201
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

    @bp.route("/profesores/<int:id>", methods=["PUT"])
    def actualizar(id):
        data = request.get_json()
        try:
            profesor = use_cases.actualizar(id, data)
            if not profesor:
                return jsonify({"error": "Profesor no encontrado"}), 404
            return jsonify(profesor.to_dict()), 200
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

    @bp.route("/profesores/<int:id>", methods=["DELETE"])
    def eliminar(id):
        eliminado = use_cases.eliminar(id)
        if not eliminado:
            return jsonify({"error": "Profesor no encontrado"}), 404
        return jsonify({"message": "Profesor eliminado"}), 200

    return bp
