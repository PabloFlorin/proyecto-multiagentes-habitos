
import requests
from bs4 import BeautifulSoup

url_sueno="https://www.healthiertogether.nhs.uk/young-person/sleep"
url_redes="https://www.infanciadigital.gob.es/uso-responsable-tecnologia-ni%C3%B1os"


def consultar_pagina(url):
    respuesta=requests.get(url=url, timeout=15)
    respuesta.raise_for_status()
    return BeautifulSoup(respuesta.content, "html.parser")


def extraer_apartado(sopa, nombre):
    for encabezado in sopa.find_all(["h2", "h3", "h4"]):
        if encabezado.get_text(" ", strip=True) == nombre:
            bloque=encabezado.find_parent("div", class_="accordian-item")
            if bloque:
                textos=[]
                for elemento in bloque.find_all(["p", "li"]):
                    texto=elemento.get_text(" ", strip=True)
                    if len(texto) > 20:
                        textos.append(texto)
                return "\n".join(textos)
    return ""


def extraer_sueno():
    soup=consultar_pagina(url_sueno)
    apartados=["Good sleep", "Sleep problems in teenagers"]
    resultados=[]

    for nombre in apartados:
        informacion = extraer_apartado(soup, nombre)
        resultados.append({ "tema": nombre, "fuente": url_sueno, "informacion": informacion})
        print("\n" + nombre)
        print(informacion)
    return resultados


def extraer_redes():
    soup=consultar_pagina(url_redes)
    contenido=soup.find("main")
    if contenido is None:
        contenido=soup

    textos=[]
    for elemento in contenido.find_all(["p", "li"]):
        texto=elemento.get_text(" ", strip=True)
        if len(texto)>25:
            textos.append(texto)

    informacion="\n".join(textos)

    print("\nRedes sociales y bienestar digital")
    print(informacion)
    return {"tema": "Redes sociales y bienestar digital", "fuente": url_redes, "informacion": informacion}


def consultar_fuentes():
    resultados=[]
    resultados.extend(extraer_sueno())
    resultados.append(extraer_redes())

    print("\nFuentes y apartados obtenidos:", len(resultados))
    return resultados


if __name__ == "__main__":
    consultar_fuentes()
