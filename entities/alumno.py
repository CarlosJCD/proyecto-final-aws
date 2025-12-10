from sqlalchemy import Column, Integer, String, Float
from database import Base

class Alumno(Base):
    __tablename__ = "alumnos"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(255))
    apellido = Column(String(255))
    matricula = Column(String(255))
    password = Column(String(255))
    promedio = Column(Float(255))
    fotoPerfilUrl = Column(String(500), nullable=True)
    
    def to_dict(self):
        return {
            "id": self.id,
            "nombres": self.nombre,
            "apellidos": self.apellido,
            "matricula": self.matricula,
            "password": self.password,
            "promedio": self.promedio,
            "fotoPerfilUrl": self.fotoPerfilUrl
        }