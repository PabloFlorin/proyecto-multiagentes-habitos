from app.docker.conexion import obtener_conexion

def consultar_informacion(tema=None):
    conexion=obtener_conexion()
    cursor=conexion.cursor()
    if tema:
        cursor.execute(
            """SELECT tema, fuente, informacion, fecha_extraccion
            FROM informacion_fuentes
            WHERE tema ILIKE %s""", 
            (f"%{tema}%",))
    else:
        cursor.execute(
            """SELECT tema, fuente, informacion, fecha_extraccion 
            FROM informacion_fuentes""")
    resultados=cursor.fetchall()

    informacion=[]
    for resultado in resultados:
        informacion.append({"tema": resultado[0], "fuente": resultado[1], "informacion": resultado[2], "fecha_extraccion": resultado[3]})
    cursor.close()
    conexion.close()
    return informacion


if __name__ == "__main__":
    resultados=consultar_informacion()

    print("\nInformacion encontrada en la base de datos:")
    for resultado in resultados:
        print("Tema:", resultado["tema"])
        print("Fuente:", resultado["fuente"])
        print("Informacion:", resultado["informacion"][:250])
    print("Total de registros:", len(resultados))
