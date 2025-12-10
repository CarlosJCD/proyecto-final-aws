from sqlalchemy.orm import Session
from entities.profesor import Profesor

class ProfesorUseCases:
    def __init__(self, db: Session):
        self.db = db

    def listar(self):
        profesores = self.db.query(Profesor).all()
        return [p.to_dict() for p in profesores]

    def obtener(self, id):
        return self.db.query(Profesor).filter(Profesor.id == id).first()

    def crear(self, data):
        valid, msg = self._validar(data)
        if not valid:
            raise ValueError(msg)

        profesor = Profesor(
            numeroEmpleado=data["numeroEmpleado"],
            nombres=data["nombres"],
            apellidos=data["apellidos"],
            horasClase=data["horasClase"]
        )

        self.db.add(profesor)
        self.db.commit()
        self.db.refresh(profesor)  # obtiene ID autogenerado por RDS

        return profesor

    def actualizar(self, id, data):
        profesor = self.obtener(id)
        if not profesor:
            return None

        valid, msg = self._validar(data)
        if not valid:
            raise ValueError(msg)

        profesor.numeroEmpleado = data["numeroEmpleado"]
        profesor.nombres = data["nombres"]
        profesor.apellidos = data["apellidos"]
        profesor.horasClase = data["horasClase"]

        self.db.commit()
        self.db.refresh(profesor)

        return profesor

    def eliminar(self, id):
        profesor = self.obtener(id)
        if not profesor:
            return False

        self.db.delete(profesor)
        self.db.commit()

        return True

    def _validar(self, data):
        campos = ("numeroEmpleado", "nombres", "apellidos", "horasClase")

        for c in campos:
            if c not in data:
                return False, "Faltan campos obligatorios"

        if not all(data[c] for c in ("numeroEmpleado", "nombres", "apellidos")):
            return False, "Campos vacíos no permitidos"

        if not isinstance(data["horasClase"], (int, float)):
            return False, "Las horas de clase deben ser numéricas"

        return True, ""
