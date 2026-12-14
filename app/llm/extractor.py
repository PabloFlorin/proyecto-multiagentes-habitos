
import json
from openai import OpenAI

# Conexion con Ollama local
cliente = OpenAI(
    base_url="http://host.docker.internal:11434/v1/",
    api_key="ollama"
)

prompt = """
Analiza el texto del usuario y responde SOLO con un JSON valido.

Primero comprueba si el texto tiene relacion con alguno de estos temas:
- Habitos de sueno.
- Uso del movil y redes sociales.
- Estudios y rendimiento academico.
- Bienestar digital y comparacion social en redes.

Si no tiene relacion, devuelve:
{
  "relevante": false,
  "motivo": "frase corta con la razon real",
  "datos": {},
  "valores_interpretados": []
}

Si tiene relacion, devuelve:
{
  "relevante": true,
  "motivo": "",
  "datos": {
    "edad": null,
    "nivel_estudios": null,
    "horas_uso_diario": null,
    "horas_extra_fin_semana": null,
    "horas_sueno": null,
    "calidad_sueno": null,
    "uso_nocturno": null,
    "comparacion_social": null,
    "genero": null,
    "plataforma_principal": null,
    "tipo_dispositivo": null
  },
  "valores_interpretados": []
}

REGLAS DE EXTRACCION:

- No inventes datos que el usuario no haya mencionado ni que no puedan deducirse razonablemente.
- edad: edad en anos.
- nivel_estudios: 1 bachillerato/FP, 2 grado, 3 master o doctorado.
- horas_uso_diario: horas diarias de uso del movil o redes.
- horas_extra_fin_semana: horas adicionales durante el fin de semana.
- horas_sueno: horas que duerme al dia.
- calidad_sueno: valor de 1 a 5. Puedes interpretar expresiones como
  "duermo muy bien" (5), "duermo bien" o "duermo bastante bien" (4), "duermo regular" (3),
  "duermo mal" (2), "duermo muy mal" (1).
- uso_nocturno: true si usa el movil en la cama o antes de dormir;
  false si afirma que no lo utiliza en esos momentos.
- comparacion_social: valor de 0 a 4. Interpreta expresiones como
  "nunca me comparo" (0), "poco" (1), "a veces" (2),
  "bastante" (3), "mucho" (4).
- plataforma_principal: nombre de la plataforma si la menciona.
- genero: solo si lo menciona.
- tipo_dispositivo: solo si lo menciona.

IMPORTANTE:
- Si un dato no aparece ni puede interpretarse, utiliza null.
- Si interpretas un valor a partir de una expresion, incluye su nombre
  en valores_interpretados.
- No confundas calidad del sueno con horas de sueno.
- No deduzcas horas de uso a partir de expresiones como "uso mucho el movil".
- No inventes valores para completar el JSON.
- Si no se menciona la edad, edad es null (nunca pongas 1 ni 0).
- valores_interpretados solo contiene NOMBRES de campos (por ejemplo \"calidad_sueno\"),
  nunca frases del usuario, y solo de campos que tengan un valor.
- Un saludo o una frase sin relacion con estos temas no es relevante.

TEXTO DEL USUARIO:
"""


# Rango permitido de cada campo: si el LLM da un valor fuera, se descarta
rangos = {
    "edad": (14, 70),
    "nivel_estudios": (1, 3),
    "horas_uso_diario": (0, 24),
    "horas_extra_fin_semana": (0, 24),
    "horas_sueno": (0, 24),
    "calidad_sueno": (1, 5),
    "comparacion_social": (0, 4)
}


campos_enteros = ["edad", "nivel_estudios", "calidad_sueno", "comparacion_social"]

campos = [
    "edad", "nivel_estudios", "horas_uso_diario", "horas_extra_fin_semana",
    "horas_sueno", "calidad_sueno", "uso_nocturno", "comparacion_social",
    "genero", "plataforma_principal", "tipo_dispositivo"
]


def limpiar_datos(datos_llm):
    datos = {}
    for campo in campos:
        datos[campo] = datos_llm.get(campo)

    # Numeros: se pasan a numero y se comprueba el rango
    for campo, (minimo, maximo) in rangos.items():
        try:
            valor = float(datos[campo])
        except (TypeError, ValueError):
            datos[campo] = None
            continue

        if minimo <= valor <= maximo:
            datos[campo] = int(valor) if campo in campos_enteros else valor
        else:
            datos[campo] = None

    # uso_nocturno solo vale si es true o false
    if not isinstance(datos["uso_nocturno"], bool):
        datos["uso_nocturno"] = None

    return datos


def extraer_datos(texto):
    respuesta = cliente.chat.completions.create(
        model="llama3.2:3b",
        messages=[
            {"role": "user", "content": prompt + texto}
        ],
        response_format={"type": "json_object"},
        temperature=0
    )

    extraido = json.loads(respuesta.choices[0].message.content)

    if not extraido.get("relevante", False):
        return {
            "relevante": False,
            "motivo": extraido.get("motivo", "El texto no esta relacionado con el proyecto.")
        }

    datos = limpiar_datos(extraido.get("datos", {}))

    # Solo se dejan nombres de campos que de verdad tienen valor
    interpretados = [
        campo for campo in extraido.get("valores_interpretados", [])
        if datos.get(campo) is not None
    ]

    return {
        "relevante": True,
        "datos": datos,
        "valores_interpretados": interpretados
    }
