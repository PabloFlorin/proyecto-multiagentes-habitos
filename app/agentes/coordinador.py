from app.agentes.investigador import investigar
from app.agentes.analizador import analizar_datos
from app.agentes.predictor import predecir


def coordinar(datos_estudiante):
    print("ANALISIS DEL ESTUDIANTE")
    print("1. INVESTIGACION")
    informacion=investigar("sueño")

    print("2. ANALISIS DE DATOS")
    correlaciones=analizar_datos()

    print("3. PREDICCION")
    nota=predecir(datos_estudiante)

    resultados={
        "informacion": informacion,
        "correlaciones": correlaciones,
        "prediccion": nota
    }
    print("\nANALISIS COMPLETADO")

    return resultados
