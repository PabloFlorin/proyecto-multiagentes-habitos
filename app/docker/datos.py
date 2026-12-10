from app.docker.conexion import obtener_conexion
from app.scraping.fuentes import consultar_fuentes


def guardar_informacion():
    resultados=consultar_fuentes()
    if not resultados:
        print("No se ha obtenido informacion.")
        return

    conexion=obtener_conexion()
    cursor=conexion.cursor()
    guardados=0

    try:
        for resultado in resultados:
            informacion=resultado["informacion"].strip()
            if not informacion:
                continue

            cursor.execute("""
                INSERT INTO informacion_fuentes (tema, fuente, informacion)
                VALUES (%s, %s, %s)
                ON CONFLICT (tema, fuente)
                DO UPDATE SET
                    informacion=EXCLUDED.informacion,
                    fecha_extraccion=CURRENT_TIMESTAMP""", 
            (resultado["tema"], resultado["fuente"], informacion))
            guardados+=1
        conexion.commit()
        print("\nInformaciones guardadas correctamente:", guardados)

    except Exception as error:
        conexion.rollback()
        print("Error al guardar la informacion:", error)

    finally:
        cursor.close()
        conexion.close()


if __name__ == "__main__":
    guardar_informacion()
