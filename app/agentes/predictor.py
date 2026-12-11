
from app.modelos.predecir import predecir_nota


def predecir(datos_estudiante):
    nota=predecir_nota(datos_estudiante)
    print("\nPrediccion del rendimiento academico:")
    print("Nota estimada:", nota)
    return nota
