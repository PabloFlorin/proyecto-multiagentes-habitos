from app.docker.info import obtener_informacion

def investigar(tema):
    informacion=obtener_informacion(tema)
    if not informacion:
        print("No se ha encontrado informacion sobre el tema.")
        return []
    print("Informacion encontrada:")
    for resultado in informacion:
        print("Tema:", resultado["tema"])
        print("Fuente:", resultado["fuente"])
        print("Informacion:", resultado["informacion"])
    return informacion
