from flask import Blueprint, jsonify, request

def create_alumno_routes(use_cases):
    bp = Blueprint("alumnos", __name__)

    @bp.route("/alumnos", methods=["GET"])
    def obtener_todos():
        return jsonify(use_cases.obtener_todos()), 200

    @bp.route("/alumnos/<int:id>", methods=["GET"])
    def obtener_por_id(id):
        alumno = use_cases.obtener_por_id(id)
        if not alumno:
            return jsonify({"error": "Alumno no encontrado"}), 404
        return jsonify(alumno.to_dict()), 200

    @bp.route("/alumnos", methods=["POST"])
    def crear():
        data = request.get_json()
        try:
            alumno = use_cases.crear(data)
            return jsonify(alumno.to_dict()), 201
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

    @bp.route("/alumnos/<int:id>", methods=["PUT"])
    def actualizar(id):
        data = request.get_json()
        try:
            alumno = use_cases.actualizar(id, data)
            if not alumno:
                return jsonify({"error": "Alumno no encontrado"}), 404
            return jsonify(alumno.to_dict()), 200
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

    @bp.route("/alumnos/<int:id>", methods=["DELETE"])
    def eliminar(id):
        eliminado = use_cases.eliminar(id)
        if not eliminado:
            return jsonify({"error": "Alumno no encontrado"}), 404
        return jsonify({"message": "Alumno eliminado"}), 200

    return bp
