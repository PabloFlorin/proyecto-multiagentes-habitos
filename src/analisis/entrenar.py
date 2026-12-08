from pathlib import Path
import joblib
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from src.analisis.preparar_datos import preparar_datos



carpeta_proyecto=Path(__file__).resolve().parents[2]
ruta_modelo=carpeta_proyecto/"src"/"modelos"/"artefactos"/"regresion_lineal.pkl"

def entrenar_modelo():
    X_entrenamiento,y_entrenamiento,X_prueba,y_prueba=preparar_datos()

    modelo=LinearRegression()
    modelo.fit(X_entrenamiento,y_entrenamiento)

    predicciones=modelo.predict(X_prueba)

    error_medio=mean_absolute_error(y_prueba,predicciones)
    error_cuadratico=np.sqrt(mean_squared_error(y_prueba,predicciones))
    resultado=r2_score(y_prueba,predicciones)

    ruta_modelo.parent.mkdir(parents=True,exist_ok=True)
    joblib.dump(modelo,ruta_modelo)

    print("Resultados del modelo:")
    print("Error medio:",round(error_medio,3))
    print("Error cuadratico:",round(error_cuadratico,3))
    print("R2:",round(resultado,3))
    print("Modelo guardado correctamente.")


if __name__ == "__main__":
    entrenar_modelo()

