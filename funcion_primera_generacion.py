from random import choice
from src.seleccionador_rutinas_app.datos import (
    bajar_peso,
    fuerza,
    hipertrofia,
)

CATALOGOS = {
    "bajar_peso": bajar_peso.ejercicios_bajar_peso,
    "fuerza": fuerza.ejercicios_fuerza,
    "hipertrofia": hipertrofia.ejercicios_hipertrofia,
}

GRUPOS = ["pecho", "espalda", "pierna", "hombro", "brazos_y_gemelos"]

def generar_individuo(objetivo: str, equipamiento_disp: set[str] | None = None):
    catalogo = CATALOGOS[objetivo]
    individuo = []

    for grupo in GRUPOS:
        candidatos = catalogo[grupo]
        if equipamiento_disp is not None:
            filtrados = [
                ej for ej in candidatos
                if set(next(iter(ej.values()))["equipamiento"]) & equipamiento_disp
            ]
            if filtrados:
                candidatos = filtrados
        individuo.append(choice(candidatos))
    return individuo

def generar_primera_generacion(objetivo: str, tam_poblacion: int = 20):
    return [generar_individuo(objetivo) for _ in range(tam_poblacion)]