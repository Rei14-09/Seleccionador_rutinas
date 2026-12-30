#Este test comprueba que la estructura de datos de los ejercicios sea consistente y válida para cada objetivo de entrenamiento.

import pytest

CLAVES_OBLIGATORIAS = {"series", "reps", "descanso_min", "musculos_trabajados", "equipamiento", "nivel"}
NIVELES_VALIDOS = {"principiante", "intermedio", "avanzado"}
GRUPOS_ESPERADOS = {"pecho", "espalda", "pierna", "hombro", "brazos_y_gemelos"}

@pytest.mark.parametrize("objetivo", ["bajar_peso", "fuerza", "hipertrofia"])
def test_estructura_de_datos_es_consistente(catalogo_completo, objetivo):
    datos = catalogo_completo[objetivo]
    
    # 1. Comprueba que están todos los grupos musculares
    assert set(datos.keys()) == GRUPOS_ESPERADOS
    
    for grupo, lista_ejercicios in datos.items():
        assert len(lista_ejercicios) > 0, f"El grupo {grupo} en {objetivo} está vacío"
        
        for item in lista_ejercicios:
            assert isinstance(item, dict) and len(item) == 1
            nombre, info = next(iter(item.items()))
            
            # 2. Comprueba que no falta ninguna clave en el ejercicio
            assert CLAVES_OBLIGATORIAS.issubset(info.keys()), f"Faltan claves en '{nombre}' ({objetivo})"
            
            # 3. Comprueba tipos y valores válidos
            assert isinstance(info["series"], int) and info["series"] > 0
            assert isinstance(info["reps"], int) and info["reps"] > 0
            assert info["nivel"] in NIVELES_VALIDOS, f"Nivel inválido en '{nombre}': {info['nivel']}"
            assert isinstance(info["equipamiento"], list) and len(info["equipamiento"]) > 0