from sqlalchemy import Column, Integer, String, DateTime, Float
from datetime import datetime
from database import Base

class Asistencia(Base):
    __tablename__ = "asistencias"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    tipo = Column(String)  # entrada, salida, break
    fecha = Column(DateTime, default=datetime.utcnow)
    latitud = Column(Float)
    longitud = Column(Float)