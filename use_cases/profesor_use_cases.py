import uuid
from entities.profesor import Profesor

class ProfesorUseCases:
    def __init__(self):
        self.profesores = []

    def listar(self):
        return [p.to_dict() for p in self.profesores]

    def obtener(self, id):
        return next((p for p in self.profesores if p.id == id), None)

    def crear(self, data):
        valid, msg = self._validar(data)
        if not valid:
            raise ValueError(msg)
        
        profesor_id = data.get("id", str(uuid.uuid4()))
        
        profesor = Profesor(profesor_id, data["numeroEmpleado"], data["nombres"], data["apellidos"], data["horasClase"])
        
        self.profesores.append(profesor)

        return profesor

    def actualizar(self, id, data):
        profesor = self.obtener(id)
        if not profesor:
            return None
        
        valid, msg = self._validar(data)
        if not valid:
            raise ValueError(msg)
        
        if data["id"]:
            profesor.id = data["id"]
        
        profesor.numeroEmpleado = data["numeroEmpleado"]
        profesor.nombres = data["nombres"]
        profesor.apellidos = data["apellidos"]
        profesor.horasClase = data["horasClase"]
        return profesor

    def eliminar(self, id):
        profesor = self.obtener(id)
        if not profesor:
            return False
        self.profesores.remove(profesor)
        return True

    def _validar(self, data):
        if not all(k in data for k in ("numeroEmpleado", "nombres", "apellidos", "horasClase")):
            return False, "Faltan campos obligatorios"
        if not all(data[k] for k in ("numeroEmpleado", "nombres", "apellidos")):
            return False, "Campos vacíos no permitidos"
        if not isinstance(data["horasClase"], (int, float)):
            return False, "Las horas de clase deben ser numéricas"
        return True, ""
