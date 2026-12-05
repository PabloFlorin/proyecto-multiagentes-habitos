
from pathlib import Path
import pandas as pd

carpeta_proyecto=Path(__file__).resolve().parents[2]
ruta_csv=carpeta_proyecto / "datos" / "CSV" / "tarjeta_datos_consolidada_H2.csv"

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
    datos=datos.dropna(subset=[columna_objetivo])

    entrenamiento=datos[datos["Split"]=="Train"]
    prueba=datos[datos["Split"]=="Test"]
    
    print("Variables que utilizaremos:")
    for columna in columnas_entrada:
        print(columna)

    print("Datos para entrenar:")
    print(entrenamiento.shape)

    print("Datos para probar:")
    print(prueba.shape)

    print("Estudiantes que no tienen nota:")
    print(4500-len(datos))


if __name__ == "__main__":
    preparar_datos()
