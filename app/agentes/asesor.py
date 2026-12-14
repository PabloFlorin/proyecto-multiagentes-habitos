from app.modelos.predecir import predecir_nota


class Asesor:

    def ejecutar(self, datos, nota_base):
        reglas=[]
        cambios=[]

        if datos["horas_sueno"]<5:
            reglas.append({"id": "R1", "si": "duermes menos de 5 horas",
                           "entonces": "dormir más es tu prioridad número uno"})
            cambios.append(("dormir 7 horas al día", {"horas_sueno": 7}))
        elif datos["horas_sueno"]<7:
            reglas.append({"id": "R2", "si": "duermes entre 5 y 7 horas",
                           "entonces": "intenta llegar a las 7 horas"})
            cambios.append(("dormir 7 horas al día", {"horas_sueno": 7}))

        if datos["uso_nocturno"]:
            reglas.append({"id": "R3", "si": "usas el móvil por la noche",
                           "entonces": "deja el móvil fuera de la cama antes de dormir"})
            cambios.append(("dejar de usar el móvil por la noche", {"uso_nocturno": False}))

        if datos["horas_uso_diario"]>=6:
            reglas.append({"id": "R4", "si": "usas el móvil 6 horas o más al día",
                           "entonces": "reduce el uso al menos 2 horas"})
            cambios.append(("bajar 2 horas el uso diario",
                            {"horas_uso_diario": max(datos["horas_uso_diario"]-2, 0)}))
        elif datos["horas_uso_diario"]>=4:
            reglas.append({"id": "R5", "si": "usas el móvil entre 4 y 6 horas al día",
                           "entonces": "prueba a reducir el uso 1 hora"})
            cambios.append(("bajar 1 hora el uso diario",
                            {"horas_uso_diario": max(datos["horas_uso_diario"]-1, 0)}))


        if datos["calidad_sueno"]<=2:
            reglas.append({"id": "R6", "si": "tu calidad de sueño es baja (1-2)",
                           "entonces": "cuida la rutina: horarios fijos y sin pantallas antes de dormir"})
            cambios.append(("mejorar la calidad del sueño hasta 4", {"calidad_sueno": 4}))


        simulaciones=[]
        todos={}
        for texto, campos in cambios:
            simulaciones.append(self.simular(datos, nota_base, texto, campos))
            todos.update(campos)

        if len(cambios)>1:
            simulaciones.append(self.simular(datos, nota_base, "hacer todos los cambios a la vez", todos))

        return {"reglas": reglas, "simulaciones": simulaciones}

    def simular(self, datos, nota_base, texto, campos):
        datos_nuevos=datos.copy()
        datos_nuevos.update(campos)
        nota_nueva=predecir_nota(datos_nuevos)
        return {"cambio": texto, "nota_nueva": nota_nueva, "diferencia": round(nota_nueva-nota_base, 2)}
