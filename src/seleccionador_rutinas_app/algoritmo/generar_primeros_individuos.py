from random import choice

if #algo:
    import src.seleccionador_rutinas_app.datos.bajar_peso as bajar_peso
elif #algo:
    import src.seleccionador_rutinas_app.datos.hipertrofia as hipertrofia
elif #algo:
    import src.seleccionador_rutinas_app.datos.fuerza as fuerza
elif #algo:
    import src.seleccionador_rutinas_app.datos.resistencia as resistencia

def generar_primeros_individuos():
    primer_individuo = []
    for grupo_muscular in ["pecho", "espalda", "pierna", "hombro", "brazos_y_gemelos"]:
        ejercicios = eval(f"{grupo_muscular}_ejercicios")
        primer_individuo.append(choice(ejercicios[grupo_muscular]))
    return primer_individuo