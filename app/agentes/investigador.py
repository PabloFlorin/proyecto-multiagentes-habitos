import io
from contextlib import redirect_stdout
from app.docker.info import obtener_informacion


class Investigador:
    def ejecutar(self):
        referencias=[]
        with redirect_stdout(io.StringIO()):
            resultados=obtener_informacion()

        for r in resultados:
            referencias.append({
                "tema": r["tema"],
                "fuente": r["fuente"],
                "resumen": self.recortar(r["informacion"])
            })

        return {"origen": "base de datos", "referencias": referencias}

    def recortar(self, texto):
        inicio=texto.find("Adolescentes")
        if inicio==-1:
            inicio=0
        return texto[inicio:inicio + 400]