from fastapi import FastAPI
from app.modelos.estudiante import DatosEstudiante
from app.modelos.predecir import predecir_nota
from app.agentes.coordinador import coordinar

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

@app.post("/estudiantes/analizar")
def analizar_estudiante(datos: DatosEstudiante):
    resultados=coordinar(datos.model_dump())

    return {
        "mensaje": "Analisis del estudiante completado",
        "resultados": {
            "informacion": resultados["informacion"],
            "correlaciones": resultados["correlaciones"].to_dict(),
            "prediccion": resultados["prediccion"]
        }
    }

