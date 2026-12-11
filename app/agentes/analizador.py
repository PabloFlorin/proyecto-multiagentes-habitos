from pathlib import Path
import pandas as pd


carpeta_proyecto=Path(__file__).resolve().parents[2]
ruta_csv=carpeta_proyecto/"datos"/"CSV"/"tarjeta_datos_consolidada_H2.csv"

def analizar_datos():
    datos=pd.read_csv(ruta_csv)
    columnas=[
        "Daily_Usage_Hours",
        "Sleep_Duration_Hours",
        "Sleep_Quality_Score",
        "Target_GPA"
    ]
    datos=datos[columnas].dropna()
    correlaciones=datos.corr()
    print("\nCorrelacion con el rendimiento academico:")
    print(correlaciones["Target_GPA"].sort_values(ascending=False))
    return correlaciones

if __name__ == "__main__":
    analizar_datos()
