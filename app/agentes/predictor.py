from app.modelos.predecir import predecir_nota


class Predictor:
    def ejecutar(self, datos):
        nota=predecir_nota(datos)
        return {"modelo": "Regresión lineal (scikit-learn)", "nota_estimada": nota}
