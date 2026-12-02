
from fastapi import FastAPI
from src.modelos.estudiante import DatosEstudiante

app=FastAPI(
    title="Asistente de estudiantes",
    description="Sistema para analizar los habitos digitales, el sueno y el rendimiento academico de estudiantes",
    version="1.0.0"
)

@app.get("/")
def inicio():
    return {
        "mensaje": "El asistente de estudiantes esta funcionando"
    }

@app.get("/estado")
def comprobar_estado():
    return {
        "estado": "funcionando"
    }

@app.post("/estudiantes/entrada")
def recibir_datos(datos: DatosEstudiante):
    return {
        "mensaje": "Datos del estudiante recibidos correctamente",
        "estudiante": datos.model_dump()
    }
