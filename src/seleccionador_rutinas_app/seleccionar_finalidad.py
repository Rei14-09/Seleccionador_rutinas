from importlib import import_module

MODULOS = {
    "bajar de peso": "bajar_peso",
    "fuerza": "fuerza",
    "hipertrofia": "hipertrofia",
    "resistencia": "resistencia",
}


def seleccionar_finalidad(finalidad):
    clave = finalidad.strip().lower()
    if clave not in MODULOS:
        raise ValueError("Finalidad no disponible")
    return import_module(f".datos.{MODULOS[clave]}", __package__)