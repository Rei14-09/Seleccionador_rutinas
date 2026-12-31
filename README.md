# Sistema inteligente de generación de rutinas

## Contexto

El [club de karate Helenos](https://www.instagram.com/helenoskarate?jplx=c3N0YXB4cW00YnZn) plantea la necesidad de desarrollar un sistema inteligente capaz de generar tablas de entrenamiento personalizadas en función de las características, necesidades y preferencias de cada usuario.

Actualmente, la elaboración de una rutina de entrenamiento requiere tener en cuenta diferentes factores, como los objetivos que se desean alcanzar, el tiempo disponible, el nivel físico, las preferencias personales y las posibles limitaciones derivadas de lesiones o molestias físicas.

El objetivo del proyecto es desarrollar una inteligencia artificial que, a partir de los datos proporcionados por el usuario, sea capaz de seleccionar los ejercicios más adecuados y organizarlos en una tabla de entrenamiento coherente.

Este problema representa un desafío de selección y optimización de ejercicios, ya que el sistema debe encontrar una combinación que satisfaga las necesidades del usuario respetando una serie de restricciones.

Entre las características que hacen interesante este proyecto destacan:

- **Múltiples variables de entrada:** el sistema tendrá que procesar diferentes características del usuario para determinar qué ejercicios son adecuados.
- **Restricciones:** deberá descartar ejercicios incompatibles con las limitaciones indicadas por el usuario.
- **Optimización:** tendrá que seleccionar y distribuir los ejercicios para aprovechar el tiempo disponible.
- **Personalización:** dos usuarios con objetivos o características diferentes podrán obtener rutinas distintas.
- **Toma de decisiones:** será necesario establecer criterios para valorar y seleccionar los ejercicios más apropiados.

El sistema utilizará técnicas de inteligencia artificial para transformar las preferencias y restricciones del usuario en una rutina de entrenamiento personalizada.

Es importante destacar que la herramienta tendrá una finalidad de orientación deportiva y no sustituirá la valoración de un profesional sanitario o entrenador cualificado. Las lesiones y restricciones médicas deberán ser supervisadas por personal competente.

## Instalación y Configuración

### Requisitos Previos

- Python 3.11

### Dependencias Principales

- A definir.

#### Producción:
- Pendiente de definir.

#### Desarrollo:
- pytest.
- ruff.

### Uso:

Crear rutinas personalizadas a partir de los requisitos proporcionados por el usuario.

### Historias de usuario:
- indicar cuántos minutos tenga disponibles para entrenar, para recibir una rutina que pueda completar sin pasarse de mi horario.
- seleccionar el equipamiento al que tenga acceso en ese momento, para que la app no me recomiende ejercicios que no puedo realizar.
- elegir qué músculos le interesa entrenar y que la app le recomiende los ejercicios teniendo eso en cuenta.
- definir el objetivo de la sesión.

## Implementación

La implementación del sistema se centrará en desarrollar un mecanismo de selección inteligente de ejercicios que permita generar rutinas adaptadas a las características de cada usuario.

El funcionamiento general del sistema se puede dividir en las siguientes etapas:

1. **Recopilación de información del usuario:**
   - Se solicitarán los datos necesarios para conocer las características y necesidades del usuario.
   - Se tendrán en cuenta sus objetivos de entrenamiento, el tiempo disponible, su nivel y las posibles limitaciones físicas.
   - Se incorporarán las demás variables que determine el club Helenos.

2. **Procesamiento de los datos:**
   - Se analizará la información proporcionada.
   - Se identificarán los objetivos principales del entrenamiento.
   - Se establecerán las restricciones que deberán respetarse durante la selección de ejercicios.

3. **Selección de ejercicios:**
   - Se consultará un catálogo de ejercicios previamente definido.
   - Cada ejercicio contará con información sobre sus características, duración, intensidad, grupos musculares implicados y posibles contraindicaciones.
   - Se descartarán aquellos ejercicios que no cumplan las restricciones establecidas.
   - Se seleccionarán los ejercicios que mejor se ajusten a los objetivos del usuario.

4. **Optimización de la rutina:**
   - Se buscará una combinación de ejercicios que se adapte al tiempo disponible.
   - Se intentará conseguir una distribución equilibrada de los ejercicios.
   - Se evitarán repeticiones innecesarias y combinaciones incompatibles.
   - Se tendrá en cuenta la coherencia general de la sesión de entrenamiento.

5. **Generación de la tabla de entrenamiento:**
   - Los ejercicios seleccionados se organizarán en una tabla.
   - Se indicará la información necesaria para realizar cada ejercicio, como su duración, número de series o repeticiones y descansos, según corresponda.
   - El resultado será una rutina personalizada que podrá consultar el usuario.

6. **Evaluación de resultados:**
   - Se comprobará que la rutina cumple las restricciones establecidas.
   - Se evaluará el grado de adaptación a los objetivos y al tiempo disponible.
   - Se podrá valorar la incorporación de mecanismos de retroalimentación para mejorar futuras recomendaciones.

### Consideraciones sobre la app

El sistema no realizará diagnósticos ni recomendará ejercicios de rehabilitación.

## Resultados

El resultado esperado del proyecto es una aplicación capaz de generar automáticamente tablas de entrenamiento personalizadas a partir de las características y necesidades de cada usuario.

Se pretende conseguir:

- Adaptación de las rutinas a diferentes objetivos de entrenamiento.
- Selección de ejercicios teniendo en cuenta las limitaciones indicadas.
- Aprovechamiento del tiempo disponible.
- Distribución coherente y equilibrada de los ejercicios.
- Generación de tablas de entrenamiento claras y fáciles de consultar.

Durante el desarrollo se realizarán pruebas con diferentes perfiles de usuario para comprobar que el sistema selecciona correctamente los ejercicios y respeta las restricciones establecidas.

*Las capturas de pantalla, ejemplos de rutinas generadas y resultados de las pruebas se incorporarán en este apartado una vez finalizado el desarrollo.*

## Referencias

- Russell, S. J., & Norvig, P. (2022). *Artificial Intelligence: A Modern Approach*. Global Edition. Pearson Education Limited.
- Hurbans, R. (2020). *Grokking Artificial Intelligence Algorithms*. Manning Publications Co.

*Se añadirán nuevas referencias bibliográficas y documentación técnica a medida que avance el proyecto.*
