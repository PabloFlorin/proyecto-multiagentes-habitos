from fastapi import FastAPI
from src.modelos.estudiante import DatosEstudiante
from src.modelos.predecir import predecir_nota

app=FastAPI(
    title="Smart Student Assistant",
    description="Sistema para analizar los habitos digitales, el sueno y el rendimiento academico de estudiantes",
    version="1.0.0"
)

@app.get("/")
def inicio():
    return {"mensaje": "Smart Student Assistant esta funcionando"}

@app.get("/estado")
def comprobar_estado():
    return {"estado": "funcionando"}

@app.post("/estudiantes/entrada")
def recibir_datos(datos: DatosEstudiante):
    return {"mensaje": "Datos del estudiante recibidos correctamente", "estudiante": datos.model_dump()}

@app.post("/estudiantes/predecir")
def predecir_estudiante(datos: DatosEstudiante):
    nota=predecir_nota(datos.model_dump())
    return {"mensaje": "Prediccion realizada correctamente", "nota_estimada": nota}
