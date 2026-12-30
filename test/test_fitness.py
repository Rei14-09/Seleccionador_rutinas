import pytest
from tu_proyecto import calcular_fitness

def test_penalizacion_por_equipamiento_no_disponible(usuario_principiante_casa):
    # Usuario solo tiene peso corporal y mancuernas
    rutina_valida = [
        {"Flexiones": {"series": 3, "reps": 10, "descanso_min": 1, "equipamiento": ["peso corporal"], "nivel": "principiante"}},
        {"Sentadilla goblet": {"series": 3, "reps": 12, "descanso_min": 1, "equipamiento": ["mancuernas"], "nivel": "principiante"}},
    ]
    
    # Incluye "polea", que el usuario NO tiene
    rutina_invalida = [
        {"Aperturas en polea": {"series": 3, "reps": 15, "descanso_min": 1, "equipamiento": ["polea"], "nivel": "principiante"}},
        {"Sentadilla goblet": {"series": 3, "reps": 12, "descanso_min": 1, "equipamiento": ["mancuernas"], "nivel": "principiante"}},
    ]

    assert calcular_fitness(rutina_valida, usuario_principiante_casa) > calcular_fitness(rutina_invalida, usuario_principiante_casa)

def test_penalizacion_por_nivel_superior():
    usuario_principiante = {"objetivo": "fuerza", "nivel": "principiante", "equipamiento": ["barra"], "tiempo_max_min": 60}
    
    rutina_principiante = [
        {"Curl de bíceps con barra": {"series": 3, "reps": 6, "descanso_min": 2, "equipamiento": ["barra"], "nivel": "principiante"}}
    ]
    rutina_avanzada = [
        {"Peso muerto convencional": {"series": 5, "reps": 3, "descanso_min": 4, "equipamiento": ["barra"], "nivel": "avanzado"}}
    ]

    assert calcular_fitness(rutina_principiante, usuario_principiante) > calcular_fitness(rutina_avanzada, usuario_principiante)

def test_penalizacion_por_exceso_de_tiempo():
    usuario_poco_tiempo = {"objetivo": "fuerza", "nivel": "avanzado", "equipamiento": ["barra"], "tiempo_max_min": 20}
    
    # 5 series x 4 min descanso = ~20+ min solo en un ejercicio
    rutina_muy_larga = [
        {"Peso muerto convencional": {"series": 5, "reps": 3, "descanso_min": 4, "equipamiento": ["barra"], "nivel": "avanzado"}},
        {"Sentadilla trasera con barra": {"series": 5, "reps": 5, "descanso_min": 4, "equipamiento": ["barra"], "nivel": "intermedio"}},
    ]
    rutina_corta = [
        {"Remo con mancuerna": {"series": 3, "reps": 6, "descanso_min": 2, "equipamiento": ["mancuernas"], "nivel": "intermedio"}}
    ]

    assert calcular_fitness(rutina_corta, usuario_poco_tiempo) > calcular_fitness(rutina_muy_larga, usuario_poco_tiempo)