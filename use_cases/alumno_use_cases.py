from sqlalchemy.orm import Session
from entities.alumno import Alumno

class AlumnoUseCases:
    def __init__(self, db: Session):
        self.db = db

    def obtener_todos(self):
        try:
            alumnos = self.db.query(Alumno).all()
            return [a.to_dict() for a in alumnos]
        finally:
            self.db.close()

    def obtener_por_id(self, id):
        try:
            return self.db.query(Alumno).filter(Alumno.id == id).first()
        finally:
            self.db.close()

    def crear(self, data):
        try:
            valid, msg = self._validar(data)
            if not valid:
                raise ValueError(msg)

            # id autogenerado → no incluyas id aquí
            alumno = Alumno(
                nombre=data["nombres"],
                apellido=data["apellidos"],
                matricula=data["matricula"],
                promedio=data["promedio"],
                password=data["password"],         # nuevo campo requerido
                fotoPerfilUrl=None                 # se agregará después con S3
            )

            self.db.add(alumno)
            self.db.commit()
            self.db.refresh(alumno)  # aquí obtiene el ID generado por RDS

            return alumno
        finally:
            self.db.close()

    def actualizar(self, id, data):
        alumno = self.db.query(Alumno).filter(Alumno.id == id).first()
        if not alumno:
            return None

        self._validar_actualizar(data)
        for key, value in data.items():
            if(key=="nombres"):
                setattr(alumno, "nombre", value)
            elif(key=="apellidos"):
                setattr(alumno, "apellido", value)
            elif(key=="matricula"):
                setattr(alumno, "matricula", value)

        self.db.commit()
        self.db.refresh(alumno)
        return alumno

    def eliminar(self, id):
        try:
            alumno = self.obtener_por_id(id)
            if not alumno:
                return False

            self.db.delete(alumno)
            self.db.commit()

            return True
        finally:
            self.db.close()

    def _validar(self, data):
        requeridos = ("nombres", "apellidos", "matricula", "promedio")
        for campo in requeridos:
            if campo not in data:
                return False, "Faltan campos obligatorios"
            if not data[campo] and campo != "promedio":
                return False, "Campos vacíos no permitidos"

        if not isinstance(data["promedio"], (int, float)):
            return False, "El promedio debe ser numérico"

        return True, ""

    def _validar_actualizar(self, data):
        campos_validos = ["nombres", "matricula", "apellidos", "promedio", "password"]

        for key, value in data.items():

            if key not in campos_validos:
                raise ValueError("Campo no permitido")
            elif(key== "nombres"): self._validar_nombre(value)
            elif(key == "matricula"): self._validar_matricula(value)
            elif(key == "apellidos"): self._validar_apellidos(value)
            elif(key == "promedio"): self._validar_promedio(value)
        
    
    def _validar_nombre(self, nombre):        
        if( not nombre ): raise ValueError("Nombre Inválido") 
        
        if( type(nombre) is not str ): raise ValueError("Nombre Inválido") 
        
        if( str(nombre).isnumeric() ): raise ValueError("Nombre Inválido") 
    
    def _validar_matricula(self, matricula):
        if(not matricula): raise ValueError("Nombre Inválido")
        
        if( type(matricula) is not str ): raise ValueError("Nombre Inválido")
        
        if( matricula.isnumeric() ): raise ValueError("Nombre Inválido")

        if( not matricula.startswith("A") ): raise ValueError("Nombre Inválido")
        
    def _validar_apellidos(self, apellido):
        if( not apellido ): raise ValueError("Apellidos Inválido") 
        
        if( type(apellido) is not str ): raise ValueError("Apellidos Inválido") 
        
        if( str(apellido).isnumeric() ): raise ValueError("Apellidos Inválido") 
        
    def _validar_promedio(self, promedio):

        if( not promedio ): raise ValueError("Promedio Inválido") 
        
        try:
            float(promedio)
        except (TypeError, ValueError):
            raise ValueError("Promedio Inválido") 
        
        if( isinstance(promedio, (int, float)) and promedio < 0 ): raise ValueError("Promedio Inválido") 
        
        
        
        