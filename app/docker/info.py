from app.docker.consultar import consultar_informacion
from app.docker.datos import guardar_informacion
from app.docker.tabla import crear_tabla


def obtener_informacion(tema=None):
    crear_tabla()
    informacion=consultar_informacion()
    if not informacion:
        print("No hay informacion guardada. Realizando scraping...")
        guardar_informacion()
    resultados=consultar_informacion(tema)
    return resultados


if __name__ == "__main__":
    resultados=obtener_informacion()
    print("Informacion obtenida:")
    for resultado in resultados:
        print("-", resultado["tema"])
    print("Total de registros:", len(resultados))
