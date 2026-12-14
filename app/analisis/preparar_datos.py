
from pathlib import Path
import pandas as pd

carpeta_proyecto=Path(__file__).resolve().parents[2]
ruta_csv=carpeta_proyecto/"app"/"datos"/"CSV"/"tarjeta_datos_consolidada_H2.csv"

columnas_entrada=[
    "Age",
    "Academic_Level_Ord",
    "Daily_Usage_Hours",
    "Weekend_Extra_Hours",
    "Sleep_Duration_Hours",
    "Sleep_Quality_Score",
    "Late_Night_Int",
    "Social_Comparison_Ord"
]

columna_objetivo="Target_GPA"

def preparar_datos():
    datos=pd.read_csv(ruta_csv)
    total_estudiantes=len(datos)

    datos=datos.dropna(subset=[columna_objetivo])

    entrenamiento=datos[datos["Split"]=="Train"]
    prueba=datos[datos["Split"]=="Test"]

    X_entrenamiento=entrenamiento[columnas_entrada]
    y_entrenamiento=entrenamiento[columna_objetivo]

    X_prueba=prueba[columnas_entrada]
    y_prueba=prueba[columna_objetivo]

    print("Variables que utilizaremos:")
    for columna in columnas_entrada:
        print(columna)

    print("Datos para entrenar:")
    print(X_entrenamiento.shape)

    print("Notas para entrenar:")
    print(y_entrenamiento.shape)

    print("Datos para probar:")
    print(X_prueba.shape)

    print("Notas para probar:")
    print(y_prueba.shape)

    print("Estudiantes que no tienen nota:")
    print(total_estudiantes-len(datos))

    return X_entrenamiento,y_entrenamiento,X_prueba,y_prueba


if __name__ == "__main__":
    X_entrenamiento,y_entrenamiento,X_prueba,y_prueba=preparar_datos()
