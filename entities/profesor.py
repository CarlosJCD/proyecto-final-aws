from sqlalchemy import Column, Integer, String
from database import Base

class Profesor(Base):
    __tablename__ = "profesores"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    numeroEmpleado = Column(String(255))
    nombres = Column(String(255))
    apellidos = Column(String(255))
    horasClase = Column(Integer)

    def to_dict(self):
        return {
            "id": self.id,
            "numeroEmpleado": self.numeroEmpleado,
            "nombres": self.nombres,
            "apellidos": self.apellidos,
            "horasClase": self.horasClase
        }
