#Aqui vamos a comprovar que lo que selecciona el usuario sea correcto y que se pueda generar una rutina acorde a sus necesidades

import pytest
from src.datos.bajar_peso import ejercicios_bajar_peso
from src.datos.furza import ejercicios_fuerza
from src.datos.hipertofia import ejercicios_hipertrofia

@pytest.fixture
def catalogo_completo():
    return {
        "bajar_peso": ejercicios_bajar_peso,
        "fuerza": ejercicios_fuerza,
        "hipertrofia": ejercicios_hipertrofia,
    }

@pytest.fixture
def usuario_principiante():
    return {
        "objetivo": "bajar_peso",
        "nivel": "principiante",
        "equipamiento": ["peso corporal", "mancuernas"],
        "grupos_musculares": ["pecho", "pierna"],
        "tiempo_max_min": 45
    }