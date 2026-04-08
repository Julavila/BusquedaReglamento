import numpy as np
import re

# 1. Dataset: 10 artículos extraídos y adaptados del Reglamento Académico
documentos_reglamento = [
    "Artículo 91: Se postula para Matrícula de Honor el estudiante con los promedios más altos.", # [cite: 671, 673]
    "Artículo 110: Las faltas disciplinarias se calificarán como leves, moderadas o graves.", # [cite: 885]
    "Artículo 52: La solicitud de cancelación de la totalidad de asignaturas se considera retiro voluntario.", # [cite: 376]
    "Artículo 41: La condición de estudiante se pierde al perder el cupo por motivos académicos.", # [cite: 296, 298]
    "Artículo 63: Se autoriza prueba supletoria al estudiante que por fuerza mayor no presenta evaluación.", # [cite: 450, 451]
    "Artículo 43: El número máximo de ausencias o fallas en una asignatura presencial es del 20 por ciento.", # [cite: 327]
    "Artículo 108: El fraude académico es una falta disciplinaria por quebrantar las normas institucionales.", # [cite: 828, 831]
    "Artículo 36: El estudiante puede solicitar reserva de cupo hasta por dos periodos académicos.", # [cite: 268]
    "Artículo 69: El estudiante puede solicitar revisión de calificación si considera que hay un error.", # [cite: 498]
    "Artículo 77: Repetir una asignatura implica cursarla nuevamente por haberla reprobado previamente." # [cite: 530]
]

# Función para preprocesar el texto (minúsculas y eliminar puntuación)
def limpiar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r'[^\w\s]', '', texto)
    return texto

# Limpiamos el dataset una sola vez
docs_limpios = [limpiar_texto(doc) for doc in documentos_reglamento]
N = len(docs_limpios)

# 2. Funciones Core del Motor de Búsqueda
def calcular_tf(termino, documento):
    """Calcula la Frecuencia del Término (TF)"""
    palabras = documento.split()
    if len(palabras) == 0: 
        return 0
    frecuencia = palabras.count(termino)
    return frecuencia / len(palabras)

def calcular_idf(termino, documentos):
    """Calcula la Frecuencia Inversa de Documento (IDF)"""
    # Contamos en cuántos documentos aparece el término
    df = sum(1 for doc in documentos if termino in doc.split())
    
    # Prevenimos división por cero si la palabra no existe en el corpus
    if df == 0:
        return 0
        
    return np.log(N / df)

def motor_de_busqueda(consulta, documentos_limpios, documentos_originales):
    """Calcula el Score Final sumando el TF-IDF de cada palabra de la consulta"""
    consulta_limpia = limpiar_texto(consulta).split()
    scores = []
    
    for i, doc in enumerate(documentos_limpios):
        score_final = 0
        # Sumar el TF-IDF de cada palabra de la consulta
        for termino in consulta_limpia:
            tf = calcular_tf(termino, doc)
            idf = calcular_idf(termino, documentos_limpios)
            score_final += tf * idf
            
        scores.append((i+1, score_final, documentos_originales[i]))
        
    # Ordenar resultados de mayor a menor score
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores

# 3. Casos de Prueba (Ejecución de búsquedas)
consultas_prueba = [
    "falta disciplinaria",
    "solicitar reserva de cupo",
    "promedios altos para beca"
]

for consulta in consultas_prueba:
    print(f"\n--- Resultados para la consulta: '{consulta}' ---")
    resultados = motor_de_busqueda(consulta, docs_limpios, documentos_reglamento)
    
    # Mostrar solo el Top 3 de documentos que tengan un score mayor a 0
    top_3 = [res for res in resultados if res[1] > 0][:3]
    
    if not top_3:
        print("No se encontraron documentos relevantes.")
    else:
        for rank, (doc_id, score, doc_original) in enumerate(top_3, 1):
            print(f"Rank {rank} | Doc {doc_id} | Score: {score:.4f} -> {doc_original}")