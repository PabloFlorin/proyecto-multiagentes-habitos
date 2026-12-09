from pathlib import Path
import numpy as np
import pandas as pd

carpeta_proyecto=Path(__file__).resolve().parents[2]
ruta_csv=carpeta_proyecto/"datos"/"CSV"/"tarjeta_datos_consolidada_H2.csv"


def comprobar_formulas():
    datos=pd.read_csv(ruta_csv)

    formulas={
        "Weekly_Total_Hours": np.round(
            5*datos["Daily_Usage_Hours"]+2*(datos["Daily_Usage_Hours"]+datos["Weekend_Extra_Hours"]), 2
        ),

        "Weekend_Binge_Ratio": np.round(
            datos["Weekend_Extra_Hours"]/(datos["Daily_Usage_Hours"]+0.1), 3
        ),

        "DSDI": np.round(
            (np.maximum(0, 8-datos["Sleep_Duration_Hours"])*(1+0.5*datos["Late_Night_Int"]))/datos["Sleep_Quality_Score"], 3
        ),

        "CWU": np.round(
            datos["Daily_Usage_Hours"]*datos["Social_Comparison_Ord"], 2
        ),

        "PSS_Clinical_Ord": pd.cut(
            datos["Perceived_Stress_Score"], bins=[-0.1, 13, 26, 40], labels=[0, 1, 2]
        ).astype(float)
    }

    for columna, calculado in formulas.items():
        diferencia=(datos[columna] - calculado).abs()
        errores=(diferencia > 0.000001).sum()

        print(f"\n{columna}")
        print(f"Registros diferentes: {errores} de {len(datos)}")

        if errores==0:
            print("Formula correcta")
        else:
            print("Hay diferencias que debemos revisar")


if __name__ == "__main__":
    comprobar_formulas()
