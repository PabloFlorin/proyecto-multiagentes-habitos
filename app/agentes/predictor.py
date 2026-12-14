from app.modelos.predecir import predecir_nota


class Predictor:
    # Estima la nota con la regresion lineal entrenada con el dataset

    def ejecutar(self, datos):
        nota=predecir_nota(datos)
        return {"modelo": "Regresión lineal (scikit-learn)", "nota_estimada": nota}
