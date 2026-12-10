
from app.docker.conexion import obtener_conexion

def crear_tabla():
    conexion=obtener_conexion()
    cursor=conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS informacion_fuentes (
            id SERIAL PRIMARY KEY,
            tema VARCHAR(250) NOT NULL,
            fuente TEXT NOT NULL,
            informacion TEXT NOT NULL,
            fecha_extraccion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE (tema, fuente)
        )
    """)

    conexion.commit()
    cursor.close()
    conexion.close()

    print("Tabla creada correctamente.")


if __name__ == "__main__":
    crear_tabla()
