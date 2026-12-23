from src.seleccionador_rutinas_app.generar_primeros_individuos import generar_primeros_individuos

def generar_primera_generacion(individuo):
    primera_generacion = {}
    repeticion = 0

    for repeticion in range(20):
        primer_individuo = generar_primeros_individuos()
        primera_generacion[f"individuo_{repeticion + 1}"] = primer_individuo
        repeticion += 1

    return primera_generacion
