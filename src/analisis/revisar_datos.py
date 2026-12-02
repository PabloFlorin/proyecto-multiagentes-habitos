
from pathlib import Path
import pandas as pd

carpeta_proyecto = Path(__file__).resolve().parent.parent
ruta_archivo = carpeta_proyecto / "data" / "raw" / "tarjeta_datos_consolidada_H2.csv"


def revisar_datos():
    if not ruta_archivo.exists():
        raise FileNotFoundError("No se encuentra el archivo CSV")

    datos = pd.read_csv(ruta_archivo)

    print("\nTamaño del archivo:")
    print(datos.shape)

    print("\nNombres de las columnas:")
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
