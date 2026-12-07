import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from src.analisis.preparar_datos import preparar_datos


def entrenar_modelo():
    X_entrenamiento, y_entrenamiento, _, _=preparar_datos()

    X_entrenamiento, X_validacion, y_entrenamiento, y_validacion=train_test_split(
        X_entrenamiento,
        y_entrenamiento,
        test_size=0.2,
        random_state=42
    )

    modelo=LinearRegression()
    modelo.fit(X_entrenamiento, y_entrenamiento)
    predicciones=modelo.predict(X_validacion)
    error_medio=mean_absolute_error(y_validacion, predicciones)
    error_cuadratico=np.sqrt(mean_squared_error(y_validacion, predicciones))
    resultado=r2_score(y_validacion, predicciones)

    print("Resultados del modelo:")
    print("Error medio:", round(error_medio, 3))
    print("Error cuadratico:", round(error_cuadratico, 3))
    print("R2:", round(resultado, 3))


if __name__ == "__main__":
    entrenar_modelo()
