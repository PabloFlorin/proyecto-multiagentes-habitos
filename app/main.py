from fastapi import FastAPI, HTTPException, Body
from app.agentes.coordinador import Coordinador
from app.llm.extractor import extraer_datos

app=FastAPI(
    title="Smart Student Assistant",
    description="Sistema multiagente para analizar los habitos digitales, el sueno y el rendimiento academico de estudiantes",
    version="1.0.0"
)
coordinador = Coordinador()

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
    print("\n" + mensaje)


@app.post("/estudiantes/analizar-texto")
def analizar_texto(texto: str=Body(embed=True)):

    try:
        if len(texto) < 10 or len(texto) > 1000:
            mensaje="El texto debe tener entre 10 y 1000 caracteres."
            mostrar(mensaje)
            return {"estado": "datos_invalidos", "mensaje": mensaje}

        
        extraccion=extraer_datos(texto)
        if not extraccion["relevante"]:
            mensaje="El texto no esta relacionado con los habitos digitales, el sueno o los estudios. Cuentame algo sobre esos temas."
            mostrar(mensaje)
            return {"estado": "no_relevante", "mensaje": mensaje}

        datos=extraccion["datos"]
        campos_pendientes=[
            campo for campo in campos_obligatorios
            if datos.get(campo) is None
        ]

        if campos_pendientes:
            faltan=", ".join(campos_obligatorios[campo] for campo in campos_pendientes)
            mensaje="Faltan datos: "+ faltan +". Escribe otra vez tu situacion incluyendo esa informacion."
            mostrar(mensaje)
            return {
                "estado": "faltan_datos",
                "datos_extraidos": datos,
                "valores_interpretados": extraccion["valores_interpretados"],
                "campos_pendientes": campos_pendientes,
                "mensaje": mensaje
            }

        if datos["horas_sueno"]+datos["horas_uso_diario"] > 24:
            raise ValueError("las horas de sueno y las de uso del movil no pueden sumar mas de 24")

        resultado=coordinador.analizar(datos)

        mostrar(resultado["mensaje"])
        return {
            "estado": "completado",
            "datos_extraidos": datos,
            "valores_interpretados": extraccion["valores_interpretados"],
            "mensaje": resultado["mensaje"],
            "resultado": resultado
        }

    except ValueError as error:
        mensaje=f"Los datos extraidos no son validos: {error}"
        mostrar(mensaje)
        return {"estado": "datos_invalidos", "mensaje": mensaje}

    except Exception as error:
        mensaje="Algo del sistema esta fallando en este momento. Comprueba que Ollama este encendido e intentalo de nuevo."
        mostrar(f"{mensaje} Detalle: {error}")
        return {"estado": "error_sistema", "mensaje": mensaje}