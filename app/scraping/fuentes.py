
import requests
from bs4 import BeautifulSoup

url_sueno="https://medlineplus.gov/spanish/healthysleep.html"
url_redes="https://www.infanciadigital.gob.es/uso-responsable-tecnologia-ni%C3%B1os"
url_estudio="https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2025.1614746/full"


def consultar_pagina(url):
    try:
        respuesta=requests.get(url=url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
        respuesta.raise_for_status()
        return BeautifulSoup(respuesta.content, "html.parser")
    except requests.exceptions.RequestException as error:
        print("Error al consultar la pagina:")
        print(url)
        print(error)
        return None


def extraer_apartado(sopa, nombre):
    contenido=sopa.find(id="topic-summary")
    if contenido is None:
        contenido=sopa

    for encabezado in contenido.find_all(["h2", "h3", "h4"]):
        if encabezado.get_text(" ", strip=True)==nombre:
            textos=[]

            for elemento in encabezado.find_next_siblings():
                if elemento.name in ["h2", "h3", "h4"]:
                    break

                if elemento.name=="p":
                    textos.append(elemento.get_text(" ", strip=True))

                elif elemento.name in ["ul", "ol"]:
                    for item in elemento.find_all("li", recursive=False):
                        textos.append(item.get_text(" ", strip=True))

            return "\n".join(textos)

    return ""


def extraer_sueno():
    sopa=consultar_pagina(url_sueno)
    if sopa is None:
        return []

    apartados=["¿Cuánto sueño necesito?", "¿Cuáles son los efectos a la salud de no dormir lo suficiente?", "¿Cómo puedo dormir mejor?"]
    resultados=[]

    for nombre in apartados:
        informacion=extraer_apartado(sopa, nombre)
        resultados.append({"tema": nombre, "fuente": url_sueno, "informacion": informacion})

        print("\n"+nombre)
        print(informacion if informacion else "No se ha encontrado informacion.")

    return resultados


def extraer_redes():
    sopa=consultar_pagina(url_redes)
    if sopa is None:
        return None

    contenido=sopa.find("main")
    if contenido is None:
        contenido=sopa

    textos=[]
    for elemento in contenido.find_all(["p", "li"]):
        if elemento.name=="li" and elemento.find("p"):
            continue
        texto=elemento.get_text(" ", strip=True)
        if len(texto)>25 and texto not in textos:
            textos.append(texto)

    informacion="\n".join(textos)

    print("\nRedes sociales y bienestar digital")
    print(informacion)

    return {"tema": "Redes sociales y bienestar digital", "fuente": url_redes, "informacion": informacion}


def extraer_estudio():
    sopa=consultar_pagina(url_estudio)
    if sopa is None:
        return None

    titulo=sopa.find("h1")
    resumen=sopa.find(id="h1")

    nombre=titulo.get_text(" ", strip=True) if titulo else "Estudio sobre redes sociales y rendimiento"
    informacion=""

    if resumen:
        informacion=resumen.get_text(" ", strip=True).replace("Abstract", "", 1).strip()

    print("\n"+nombre)
    print(informacion if informacion else "No se ha encontrado el resumen.")

    return {"tema": nombre, "fuente": url_estudio, "informacion": informacion}


def consultar_fuentes():
    resultados=[]
    resultados.extend(extraer_sueno())

    redes=extraer_redes()
    if redes is not None:
        resultados.append(redes)

    estudio=extraer_estudio()
    if estudio is not None:
        resultados.append(estudio)

    print("Fuentes y apartados obtenidos:", len(resultados))
    return resultados


if __name__ == "__main__":
    consultar_fuentes()
