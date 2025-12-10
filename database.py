

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# Cambia esto cuando tengas tu endpoint real
DATABASE_URL = os.getenv("DATABASE_URL")

# Ejemplo MySQL si usas ese motor:
# DATABASE_URL = "mysql+pymysql://admin:PASSWORD@ENDPOINT:3306/sicei"

# Crear motor de conexión
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,        # evita conexiones muertas
    pool_recycle=300           # renueva conexiones si duran mucho
)

# Crear clase SessionLocal
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para modelos ORM
Base = declarative_base()

# Dependency para controladores
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


