import uuid
from entities.alumno import Alumno

class AlumnoUseCases:
    def __init__(self):
        self.alumnos = []

    def obtener_todos(self):
        return [a.to_dict() for a in self.alumnos]

    def obtener_por_id(self, id):
        return next((a for a in self.alumnos if a.id == id), None)

    def crear(self, data):
        valid, msg = self._validar(data)
        if not valid:
            raise ValueError(msg)
        
        alumno_id = data.get("id", str(uuid.uuid4()))
        
        alumno = Alumno(alumno_id, data["nombres"], data["apellidos"], data["matricula"], data["promedio"])
        
        self.alumnos.append(alumno)
        return alumno

    def actualizar(self, id, data):
        alumno = self.obtener_por_id(id)
        if not alumno:
            return None
        
        valid, msg = self._validar(data)
        if not valid:
            raise ValueError(msg)
        
        if data["id"]: 
            alumno.id = data["id"]
        
        alumno.nombres = data["nombres"]
        alumno.apellidos = data["apellidos"]
        alumno.matricula = data["matricula"]
        alumno.promedio = data["promedio"]
        return alumno

    def eliminar(self, id):
        alumno = self.obtener_por_id(id)
        if not alumno:
            return False
        self.alumnos.remove(alumno)
        return True

    def _validar(self, data):
        if not all(k in data for k in ("nombres", "apellidos", "matricula", "promedio")):
            return False, "Faltan campos obligatorios"
        if not all(data[k] for k in ("nombres", "apellidos", "matricula")):
            return False, "Campos vacíos no permitidos"
        if not isinstance(data["promedio"], (int, float)):
            return False, "El promedio debe ser numérico"
        return True, ""