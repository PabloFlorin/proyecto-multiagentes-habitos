import io
import json
from contextlib import redirect_stdout
from pathlib import Path
from app.docker.info import obtener_informacion

ruta_cache=Path(__file__).resolve().parents[1]/"datos"/"referencias_cache.json"


class Investigador:
    # Busca referencias externas (scraping guardado en Postgres).
    # Si la base de datos falla, usa el JSON local de respaldo.

    def ejecutar(self):
        origen="base de datos"
        referencias=[]
        try:
            # Se ocultan los print de la base de datos y el scraping para que el terminal solo muestre el mensaje
            with redirect_stdout(io.StringIO()):
                resultados=obtener_informacion()
            for r in resultados:
                referencias.append({
                    "tema": r["tema"],
                    "fuente": r["fuente"],
                    "resumen": self.recortar(r["informacion"])
                })
        except Exception as error:
            print("No se ha podido usar la base de datos:", error)

        if referencias:
            self.guardar_cache(referencias)
        else:
            origen="cache local"
            referencias=self.leer_cache()

        return {"origen": origen, "referencias": referencias}

    def recortar(self, texto):
        # En el texto de sueño se empieza por la parte de adolescentes y adultos
        inicio = texto.find("Adolescentes")
        if inicio == -1:
            inicio = 0
        return texto[inicio:inicio + 400]

    def guardar_cache(self, referencias):
        ruta_cache.parent.mkdir(parents=True, exist_ok=True)
        with open(ruta_cache, "w", encoding="utf-8") as archivo:
            json.dump(referencias, archivo, ensure_ascii=False, indent=2)

    def leer_cache(self):
        if not ruta_cache.exists():
            return []
        with open(ruta_cache, encoding="utf-8") as archivo:
            return json.load(archivo)
