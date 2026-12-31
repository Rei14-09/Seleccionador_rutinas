from random import choice

def generar_primeros_individuos():
    primer_individuo = []
    for grupo_muscular in ["pecho", "espalda", "pierna", "hombro", "brazos_y_gemelos"]:
        ejercicios = eval(f"{grupo_muscular}_ejercicios")
        primer_individuo.append(choice(ejercicios[grupo_muscular]))
    return primer_individuo