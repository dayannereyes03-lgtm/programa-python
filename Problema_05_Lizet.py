"""
Fase 5 - Evaluación Final POA
Problema 5 - Horas trabajadas por el equipo
Autora: Lizet Dayanne Reyes Solano
Grupo: 213022_467
Curso: Fundamentos de Programación (213022) - UNAD
"""

# Matriz: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
HORAS = [
    ["Ana", 8, 8, 9, 8, 8],
    ["Carlos", 9, 10, 9, 10, 9],
    ["Marta", 7, 8, 8, 8, 8],
    ["Luis", 8, 8, 8, 8, 8],
]

LIMITE_HORAS = 40


def calcular_total_y_clasificar(horas_dias, limite):
    """Suma las horas de la semana y clasifica la jornada.

    Devuelve el total de horas y la clasificación.
    """
    total = 0
    for horas in horas_dias:
        total = total + horas

    if total > limite:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el total y la clasificación de cada recurso."""
    print("INFORME DE HORAS SEMANALES")
    print("--------------------------")
    for fila in matriz:
        nombre = fila[0]
        horas_dias = fila[1:]
        total, clasificacion = calcular_total_y_clasificar(horas_dias, LIMITE_HORAS)
        print(f"{nombre} | Total: {total} horas | Jornada: {clasificacion}")


mostrar_informe(HORAS)
