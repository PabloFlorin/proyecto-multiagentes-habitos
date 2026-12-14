
import uuid

from fastapi import FastAPI, HTTPException
from app.modelos.estudiante import DatosEstudiante, TextoEstudiante
from app.agentes.coordinador import Coordinador
from app.llm.extractor import extraer_datos


app = FastAPI(
    title="Smart Student Assistant",
    description="Sistema multiagente para analizar los habitos digitales, el sueno y el rendimiento academico de estudiantes",
    version="1.0.0"
)

coordinador = Coordinador()
conversaciones = {}


@app.post("/estudiantes/analizar-texto")
def analizar_texto(entrada: TextoEstudiante):
    try:
        # Recuperar o crear una conversacion
        if entrada.conversation_id is None:
            conversation_id = str(uuid.uuid4())
            datos_guardados = {}
        else:
            conversation_id = entrada.conversation_id
            datos_guardados = conversaciones.get(conversation_id, {})

        # Extraer los datos del mensaje
        extraccion = extraer_datos(entrada.texto)

        if not extraccion["relevante"]:
            print("Texto no relevante.")
            print("Mensaje:", extraccion["motivo"])

            return {
                "estado": "no_relevante",
                "mensaje": "El texto no esta relacionado con los habitos digitales, el sueno o los estudios. Cuentame algo sobre esos temas."
            }

        # Incorporar los datos nuevos a los anteriores
        datos_nuevos = extraccion["datos"].model_dump()

        for campo, valor in datos_nuevos.items():
            if valor is not None:
                datos_guardados[campo] = valor

        # Campos necesarios para el predictor
        campos_obligatorios = [
            "edad",
            "nivel_estudios",
            "horas_uso_diario",
            "horas_extra_fin_semana",
            "horas_sueno",
            "calidad_sueno",
            "uso_nocturno",
            "comparacion_social"
        ]

        campos_pendientes = [
            campo for campo in campos_obligatorios
            if datos_guardados.get(campo) is None
        ]

        # Guardar los datos mientras falten campos
        if campos_pendientes:
            conversaciones[conversation_id] = datos_guardados

            respuesta = {
                "estado": "faltan_datos",
                "conversation_id": conversation_id,
                "datos_extraidos": datos_guardados,
                "valores_interpretados": extraccion["valores_interpretados"],
                "campos_pendientes": campos_pendientes,
                "mensaje": "Necesito algunos datos mas para completar el analisis."
            }

            print("\nRESPUESTA DEL SISTEMA:")
            print(respuesta)

            return respuesta

        # Crear el estudiante cuando todos los datos estan completos
        estudiante = DatosEstudiante(**datos_guardados)

        resultado = coordinador.analizar(estudiante)

        respuesta = {
            "estado": "completado",
            "conversation_id": conversation_id,
            "datos_extraidos": estudiante.model_dump(),
            "valores_interpretados": extraccion["valores_interpretados"],
            "resultado": resultado
        }

        # Mostrar el resultado en el terminal
        print("\nANALISIS COMPLETADO")
        print("Datos del estudiante:", estudiante.model_dump())
        print("Resultado:", resultado)

        conversaciones.pop(conversation_id, None)

        return respuesta

    except ValueError as error:
        print("\nERROR DE VALIDACION:", error)
        raise HTTPException(
            status_code=422,
            detail=f"Los datos extraidos no son validos: {error}"
        )

    except Exception as error:
        print("\nERROR:", error)
        raise HTTPException(
            status_code=503,
            detail=f"No se pudo usar el LLM: {error}"
        )
