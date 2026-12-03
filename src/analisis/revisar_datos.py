
from pathlib import Path
import pandas as pd

carpeta_proyecto=Path(__file__).resolve().parents[2]
ruta_csv=carpeta_proyecto/"datos"/"CSV"/"tarjeta_datos_consolidada_H2.csv"


def revisar_datos():
    datos=pd.read_csv(ruta_csv)

    print("\nTamaño del dataset:")
    print(datos.shape)

    print("\nColumnas:")
    print(datos.columns.tolist())

    print("\nTipos de datos:")
    print(datos.dtypes)

    print("\nDatos que faltan:")
    print(datos.isnull().sum())

    print("\nFilas repetidas:")
    print(datos.duplicated().sum())

    print("\nPrimeros registros:")
    print(datos.head())


if __name__ == "__main__":
    revisar_datos()
