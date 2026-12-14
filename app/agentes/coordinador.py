
from app.agentes.investigador import Investigador
from app.agentes.predictor import Predictor
from app.agentes.asesor import Asesor


def coma(numero):
    return str(round(numero, 2)).replace(".", ",")

def convertir_a_10(numero):
    return round(numero * 2.5, 2)


class Coordinador:

    def __init__(self):
        self.investigador=Investigador()
        self.predictor=Predictor()
        self.asesor=Asesor()

    def analizar(self, estudiante):
        datos=estudiante.model_dump()

        # Enrutamiento hibrido
        extremos=self.buscar_extremos(datos)
        factores=self.buscar_factores(datos)

        if extremos:
            ruta="rapida"
            motivo="Valor extremo: "+", ".join(extremos)+". Se aplica la regla crítica sin consultar fuentes."
        elif len(factores)>=2:
            ruta="completa"
            motivo="Varios factores combinados: "+", ".join(factores)+"."
        else:
            ruta="sin_riesgo"
            motivo="No hay valores extremos ni varios factores de riesgo a la vez."

        prediccion=self.predictor.ejecutar(datos)
        nota=prediccion["nota_estimada"]

        origen=None
        referencias=[]
        if ruta=="completa":
            investigacion=self.investigador.ejecutar()
            origen=investigacion["origen"]
            referencias=investigacion["referencias"]

        consejos=self.asesor.ejecutar(datos, nota)

        nota_mostrada=convertir_a_10(nota)

        simulaciones_mostradas=[]
        for simulacion in consejos["simulaciones"]:
            simulaciones_mostradas.append({
                "cambio": simulacion["cambio"],
                "nota_nueva": convertir_a_10(simulacion["nota_nueva"]),
                "diferencia": convertir_a_10(simulacion["diferencia"])
            })

        consejos_mostrados={
            "reglas": consejos["reglas"],
            "simulaciones": simulaciones_mostradas
        }

        mensaje=self.crear_mensaje(
            ruta, extremos, nota_mostrada,
            consejos_mostrados, len(referencias)
        )

        return {
            "ruta": ruta,
            "motivo_ruta": motivo,
            "nota_estimada": nota_mostrada,
            "origen_referencias": origen,
            "referencias": referencias,
            "reglas_activadas": consejos["reglas"],
            "simulaciones": simulaciones_mostradas,
            "mensaje": mensaje
        }

    def buscar_extremos(self, datos):
        extremos=[]
        if datos["horas_sueno"]<5:
            extremos.append("duermes menos de 5 horas")
        if datos["horas_uso_diario"]>=8:
            extremos.append("usas el móvil 8 horas o más al día")
        return extremos

    def buscar_factores(self, datos):
        factores=[]
        if datos["horas_sueno"]<7:
            factores.append("sueño por debajo de 7 horas")
        if datos["uso_nocturno"]:
            factores.append("uso nocturno del móvil")
        if datos["horas_uso_diario"]>=4:
            factores.append("4 o más horas diarias de uso")
        if datos["calidad_sueno"]<=2:
            factores.append("calidad de sueño baja")
        return factores

    def crear_mensaje(self, ruta, extremos, nota, consejos, num_referencias):
        texto=""
        if ruta=="rapida":
            texto+="Atención: "+" y ".join(extremos)+". "
        texto+=f"Con tus hábitos actuales tu nota estimada es {coma(nota)} sobre 10. "

        mejoran=[s for s in consejos["simulaciones"] if s["diferencia"]>0.025]
        no_mejoran=[s for s in consejos["simulaciones"] if s["diferencia"]<=0.025]

        if not consejos["simulaciones"]:
            texto+="No veo hábitos claros que cambiar según las reglas. "
        for s in mejoran:
            texto+=f"Si consigues {s['cambio']}, tu nota podría subir unos {coma(s['diferencia'])} puntos. "
        if no_mejoran:
            texto+="En otros cambios el modelo no aprecia una mejora clara. "

        if num_referencias>0:
            plural="referencia externa" if num_referencias==1 else "referencias externas"
            texto+=f"He contrastado tu perfil con {num_referencias} {plural} (campo 'referencias'). "

        texto+="Es una estimación orientativa del modelo, no significa que un cambio cause esa subida."
        return texto
