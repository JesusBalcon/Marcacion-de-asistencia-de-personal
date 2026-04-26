from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from database import engine, SessionLocal
import models
from geopy.distance import geodesic

# Crear tablas
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# 🔥 CORS (IMPORTANTE)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 📍 UBICACIÓN (puedes cambiar luego)
UBICACION_TRABAJO = (-12.0500, -77.1200)

# 🔥 RADIO AMPLIO PARA PRUEBAS
RADIO_METROS = 30000  # 30 km

class AsistenciaCreate(BaseModel):
    nombre: str
    tipo: str
    latitud: float
    longitud: float

# ✅ REGISTRAR
@app.post("/marcar")
def marcar_asistencia(data: AsistenciaCreate):
    db = SessionLocal()

    ubicacion_empleado = (data.latitud, data.longitud)
    distancia = geodesic(UBICACION_TRABAJO, ubicacion_empleado).meters

    if distancia > RADIO_METROS:
        raise HTTPException(
            status_code=400,
            detail=f"Fuera del área ({int(distancia)} metros)"
        )

    nueva = models.Asistencia(
        nombre=data.nombre,
        tipo=data.tipo,
        latitud=data.latitud,
        longitud=data.longitud
    )

    db.add(nueva)
    db.commit()
    db.refresh(nueva)

    return {
        "mensaje": "Asistencia registrada",
        "distancia_metros": int(distancia)
    }

# 📋 LISTAR
@app.get("/asistencias")
def listar_asistencias():
    db = SessionLocal()
    return db.query(models.Asistencia).all()