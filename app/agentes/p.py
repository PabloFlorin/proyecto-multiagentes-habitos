from app.agentes.coordinador import coordinar

datos={
    "edad": 21,
    "nivel_estudios": 2,
    "horas_uso_diario": 4,
    "horas_extra_fin_semana": 2,
    "horas_sueno": 7,
    "calidad_sueno": 4,
    "uso_nocturno": True,
    "comparacion_social": 3
}

resultados=coordinar(datos)

print("\nRESULTADOS FINALES:")
print("Prediccion:", resultados["prediccion"])