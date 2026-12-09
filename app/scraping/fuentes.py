
import requests
from bs4 import BeautifulSoup

url="https://www.healthiertogether.nhs.uk/young-person/sleep"

apartados=["Good sleep", "Sleep problems in teenagers"]

def extraer_apartado(soup, nombre):
    for encabezado in soup.find_all(["h2", "h3", "h4"]):
        if encabezado.get_text(" ", strip=True) == nombre:
            bloque = encabezado.find_parent("div", class_="accordian-item")
            if bloque:
                textos = []
                for elemento in bloque.find_all(["p", "li"]):
                    texto = elemento.get_text(" ", strip=True)
                    if len(texto) > 20:
                        textos.append(texto)

                return "\n".join(textos)
    return ""


def extraer_informacion():
    respuesta=requests.get(url=url, timeout=10)
    respuesta.raise_for_status()

    soup=BeautifulSoup(respuesta.content, "html.parser")
    resultados=[]

    for nombre in apartados:
        informacion=extraer_apartado(soup, nombre)
        resultados.append({"apartado": nombre, "informacion": informacion, "fuente": url})
        
        print("\n" + nombre)
        print("-" * 40)
        if informacion:
            print(informacion)
        else:
            print("No se ha encontrado informacion.")

    return resultados


if __name__ == "__main__":
    extraer_informacion()
