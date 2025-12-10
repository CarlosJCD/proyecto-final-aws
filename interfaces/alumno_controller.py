import boto3
import uuid
import os
import time
import secrets
from flask import Blueprint, jsonify, request
from sqlalchemy.orm import Session

from database import get_db
from entities.alumno import Alumno
from use_cases.alumno_use_cases import AlumnoUseCases

def create_alumno_routes():
    bp = Blueprint("alumnos", __name__)

    s3 = boto3.client(
         "s3",
         aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
         aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
         aws_session_token=os.getenv("AWS_SESSION_TOKEN"),
         region_name=os.getenv("AWS_REGION"),
     )
    sns = boto3.client(
        "sns",
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        aws_session_token=os.getenv("AWS_SESSION_TOKEN"),
        region_name=os.getenv("AWS_REGION"),
    )


    BUCKET = os.getenv("AWS_BUCKET")
    TOPIC_ARN = os.getenv("SNS_TOPIC_ARN")

    dynamo = boto3.resource(
        "dynamodb",
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        aws_session_token=os.getenv("AWS_SESSION_TOKEN"),
        region_name=os.getenv("AWS_REGION"),
    )

    tabla = dynamo.Table(os.getenv("DYNAMO_TABLE"))


    
    # Obtener la sesión SQLAlchemy por request
    def get_use_case():
        db = next(get_db())
        return AlumnoUseCases(db)

    @bp.route("/alumnos", methods=["GET"])
    def obtener_todos():
        service = get_use_case()
        return jsonify(service.obtener_todos()), 200

    @bp.route("/alumnos/<int:id>", methods=["GET"])
    def obtener_por_id(id):
        service = get_use_case()
        alumno = service.obtener_por_id(id)
        if not alumno:
            return jsonify({"error": "Alumno no encontrado"}), 404
        return jsonify(alumno.to_dict()), 200

    @bp.route("/alumnos", methods=["POST"])
    def crear():
        service = get_use_case()
        data = request.get_json()
        
        try:
            alumno = service.crear(data)
            return jsonify(alumno.to_dict()), 201
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

    @bp.route("/alumnos/<int:id>", methods=["PUT"])
    def actualizar(id):
        service = get_use_case()
        data = request.get_json()
        try:
            alumno = service.actualizar(id, data)
            service.db.refresh(alumno)
            if not alumno:
                return jsonify({"error": "Alumno no encontrado"}), 404
            
            return jsonify(alumno.to_dict()), 200
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

    @bp.route("/alumnos/<int:id>", methods=["DELETE"])
    def eliminar(id):
        service = get_use_case()
        resultado = service.eliminar(id)
        if not resultado:
            return jsonify({"error": "Alumno no encontrado"}), 404
        return jsonify({"message": "Alumno eliminado"}), 200

    @bp.route("/alumnos/<int:id>/fotoPerfil", methods=["POST"])
    def subir_foto(id):
        service = get_use_case()

        alumno = service.db.query(Alumno).filter(Alumno.id == id).first()
        if not alumno:
             return jsonify({"error": "Alumno no encontrado"}), 404

        if "foto" not in request.files:
            return jsonify({"error": "Falta archivo"}), 400

        file = request.files["foto"]


        file_key = f"alumnos/{id}_{uuid.uuid4()}.jpg"


        s3.upload_fileobj(
            file,
            BUCKET,
            file_key,
            ExtraArgs={"ACL": "public-read", "ContentType": file.content_type},
        )

        url_publica = f"https://{BUCKET}.s3.amazonaws.com/{file_key}"

        alumno.fotoPerfilUrl = url_publica
        service.db.commit()
        service.db.refresh(alumno)

        return jsonify(alumno.to_dict()), 200

    @bp.route("/alumnos/<int:id>/email", methods=["POST"])
    def enviar_correo(id):
        alumno = get_use_case().obtener_por_id(id)
        if not alumno:
            return jsonify({"error": "Alumno no encontrado"}), 404

        mensaje = {
            "nombre": alumno.nombre,
            "apellido": alumno.apellido,
            "promedio": alumno.promedio
        }
        sns.publish(
            TopicArn=TOPIC_ARN,
            Message=str(mensaje)
        )

        return jsonify({"status": "correo enviado"}), 200
    
    @bp.route("/alumnos/<int:id>/session/login", methods=["POST"])
    def login(id):
        body = request.get_json()
        password = body.get("password")

        alumno = get_use_case().obtener_por_id(id)
        if not alumno:
            return jsonify({"error": "Alumno no encontrado"}), 404

        # password viene en entidad alumno, ajusta el nombre si usas otro
        if alumno.password != password:
            return jsonify({"error": "Credenciales inválidas"}), 400

        session_id = str(uuid.uuid4())
        session_str = secrets.token_hex(64)  # 128 chars

        item = {
            "id": session_id,
            "fecha": int(time.time()),
            "alumnoId": id,
            "active": True,
            "sessionString": session_str,
        }

        tabla.put_item(Item=item)

        return jsonify({"sessionString": session_str}), 200

    @bp.route("/alumnos/<int:id>/session/verify", methods=["POST"])
    def verify(id):
        body = request.get_json()
        session_str = body.get("sessionString")

        # Buscar por sessionString requiere scan
        result = tabla.scan(
            FilterExpression="sessionString = :s AND alumnoId = :a",
            ExpressionAttributeValues={
                ":s": session_str,
                ":a": id
            }
        )

        items = result.get("Items", [])
        if not items:
            return jsonify({"valid": False}), 400

        sesion = items[0]

        if sesion["active"] is True:
            return jsonify({"valid": True}), 200
        
        return jsonify({"valid": False}), 400
    
    @bp.route("/alumnos/<int:id>/session/logout", methods=["POST"])
    def logout(id):
        body = request.get_json()
        session_str = body.get("sessionString")

        result = tabla.scan(
            FilterExpression="sessionString = :s AND alumnoId = :a",
            ExpressionAttributeValues={
                ":s": session_str,
                ":a": id
            }
        )

        items = result.get("Items", [])
        if not items:
            return jsonify({"error": "Sesión no encontrada"}), 400

        sesion = items[0]

        tabla.update_item(
            Key={"id": sesion["id"]},
            UpdateExpression="SET active = :f",
            ExpressionAttributeValues={":f": False}
        )

        return jsonify({"status": "logout ok"}), 200

    return bp
