
from pathlib import Path
import joblib
import pandas as pd

carpeta_proyecto=Path(__file__).resolve().parents[2]
ruta_modelo=carpeta_proyecto/"app"/"modelos"/"artefactos"/"regresion_lineal.pkl"


def predecir_nota(datos):
    modelo=joblib.load(ruta_modelo)

    datos_estudiante=pd.DataFrame([{
        "Age": datos["edad"],
        "Academic_Level_Ord": datos["nivel_estudios"],
        "Daily_Usage_Hours": datos["horas_uso_diario"],
        "Weekend_Extra_Hours": datos["horas_extra_fin_semana"],
        "Sleep_Duration_Hours": datos["horas_sueno"],
        "Sleep_Quality_Score": datos["calidad_sueno"],
        "Late_Night_Int": int(datos["uso_nocturno"]),
        "Social_Comparison_Ord": datos["comparacion_social"]
    }])

    prediccion=modelo.predict(datos_estudiante)[0]
    return round(float(prediccion),2)
