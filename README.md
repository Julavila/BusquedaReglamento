# Motor de Búsqueda con TF-IDF: Reglamento Académico

## Descripción del Proyecto
Este proyecto implementa un motor de búsqueda basado en el modelo TF-IDF (Term Frequency - Inverse Document Frequency) diseñado para recuperar información específica de un reglamento académico. Permite a los usuarios ingresar consultas (como "falta disciplinaria" o "reserva de cupo") y obtener un ranking de los artículos más relevantes del reglamento, priorizando los fragmentos matemáticamente más concordantes con la búsqueda.

## Requisitos
Para ejecutar este proyecto, necesitas tener instalado Python y la biblioteca `numpy`.

```bash
pip install numpy
```

## Instrucciones de Ejecución
1. Clona este repositorio en tu máquina local:
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   ```
2. Navega al directorio del proyecto:
   ```bash
   cd <NOMBRE_DEL_DIRECTORIO>
   ```
3. Ejecuta el script principal:
   ```bash
   python busqueda.py
   ```

## Estructura del Código
El sistema está construido sobre tres funciones matemáticas principales:

* **`calcular_tf(termino, documento)`**: Calcula la Frecuencia del Término (TF), determinando qué tan frecuente es una palabra dentro de un documento específico.
* **`calcular_idf(termino, documentos)`**: Calcula la Frecuencia Inversa de Documento (IDF), evaluando qué tan rara (y por ende, importante) es una palabra en el conjunto total de documentos. Implementa suavizado matemático para evitar divisiones por cero.
* **`motor_de_busqueda(consulta, documentos_limpios, documentos_originales)`**: Procesa consultas de múltiples palabras, limpia el texto (minúsculas y sin signos de puntuación) y calcula el Score Final sumando el TF-IDF de cada palabra.

## Ejemplos de Ejecución

Al ejecutar el script, la consola procesará los casos de prueba definidos y mostrará el *Top 3* de documentos relevantes para cada consulta. 

**Ejemplo de salida en consola:**

```text
--- Resultados para la consulta: 'falta disciplinaria' ---
Rank 1 | Doc 7 | Score: 0.3289 -> Artículo 108: El fraude académico es una falta disciplinaria por quebrantar las normas institucionales.

--- Resultados para la consulta: 'solicitar reserva de cupo' ---
Rank 1 | Doc 8 | Score: 0.4309 -> Artículo 36: El estudiante puede solicitar reserva de cupo hasta por dos periodos académicos.
Rank 2 | Doc 4 | Score: 0.1414 -> Artículo 41: La condición de estudiante se pierde al perder el cupo por motivos académicos.
Rank 3 | Doc 9 | Score: 0.1414 -> Artículo 69: El estudiante puede solicitar revisión de calificación si considera que hay un error.

--- Resultados para la consulta: 'promedios altos para beca' ---
Rank 1 | Doc 1 | Score: 0.4605 -> Artículo 91: Se postula para Matrícula de Honor el estudiante con los promedios más altos.
```
**Imagen:**
<img width="1368" height="938" alt="image" src="https://github.com/user-attachments/assets/74382d73-b363-44e6-9d35-8690187930e4" />

