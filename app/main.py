from fastapi import FastAPI, HTTPException, Body
from app.agentes.coordinador import Coordinador
from app.llm.extractor import extraer_datos


app = FastAPI(
    title="Smart Student Assistant",
    description="Sistema multiagente para analizar los habitos digitales, el sueno y el rendimiento academico de estudiantes",
    version="1.0.0"
)

coordinador = Coordinador()

# Campos necesarios para el predictor y como se llaman en el mensaje
campos_obligatorios = {
    "edad": "la edad",
    "nivel_estudios": "el nivel de estudios",
    "horas_uso_diario": "las horas de uso diario del movil",
    "horas_extra_fin_semana": "las horas extra del fin de semana",
    "horas_sueno": "las horas de sueno",
    "calidad_sueno": "la calidad del sueno",
    "uso_nocturno": "si usas el movil antes de dormir",
    "comparacion_social": "cuanto te comparas en redes"
}


def mostrar(mensaje):
    # En el terminal solo sale lo mismo que contesta el sistema
    print("\n" + mensaje)


@app.post("/estudiantes/analizar-texto")
def analizar_texto(texto: str = Body(embed=True)):
    # Validacion manual del texto
    if len(texto) < 10 or len(texto) > 1000:
        raise HTTPException(
            status_code=422,
            detail="El texto debe tener entre 10 y 1000 caracteres"
        )

    try:
        extraccion = extraer_datos(texto)

        if not extraccion["relevante"]:
            mensaje = "El texto no esta relacionado con los habitos digitales, el sueno o los estudios. Cuentame algo sobre esos temas."
            mostrar(mensaje)
            return {"estado": "no_relevante", "mensaje": mensaje}

        datos = extraccion["datos"]

        campos_pendientes = [
            campo for campo in campos_obligatorios
            if datos.get(campo) is None
        ]

        if campos_pendientes:
            faltan = ", ".join(campos_obligatorios[campo] for campo in campos_pendientes)
            mensaje = "Faltan datos: " + faltan + ". Escribe otra vez tu situacion incluyendo esa informacion."
            mostrar(mensaje)
            return {
                "estado": "faltan_datos",
                "datos_extraidos": datos,
                "valores_interpretados": extraccion["valores_interpretados"],
                "campos_pendientes": campos_pendientes,
                "mensaje": mensaje
            }

        # Validacion manual: un dia no tiene mas de 24 horas
        if datos["horas_sueno"] + datos["horas_uso_diario"] > 24:
            raise ValueError("las horas de sueno y las de uso del movil no pueden sumar mas de 24")

        resultado = coordinador.analizar(datos)

        mostrar(resultado["mensaje"])
        return {
            "estado": "completado",
            "datos_extraidos": datos,
            "valores_interpretados": extraccion["valores_interpretados"],
            "mensaje": resultado["mensaje"],
            "resultado": resultado
        }

    except ValueError as error:
        mostrar("Los datos extraidos no son validos: " + str(error))
        raise HTTPException(status_code=422, detail=f"Los datos extraidos no son validos: {error}")

    except Exception as error:
        mostrar("No se pudo usar el LLM: " + str(error))
        raise HTTPException(status_code=503, detail=f"No se pudo usar el LLM: {error}")
