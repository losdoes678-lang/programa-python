"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 5: Horas semanales trabajadas y clasificación de la jornada
"""

# ---------------------------------------------------------------
# CONSTANTE (umbral de la lógica de negocio)
# ---------------------------------------------------------------
LIMITE_HORAS = 40


# ---------------------------------------------------------------
# MÓDULO (FUNCIÓN): calcula el total semanal y clasifica la jornada
# ---------------------------------------------------------------
def calcular_jornada(horas_diarias):
    """Recibe la lista de horas de lunes a viernes de un recurso.
    Devuelve el total semanal y la clasificación de su jornada."""
    total = 0
    for horas in horas_diarias:        # estructura de repetición (acumulador)
        total = total + horas

    if total > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


# ---------------------------------------------------------------
# PROCEDIMIENTO: mostrar el informe
# ---------------------------------------------------------------
def mostrar_informe(matriz):
    """Recorre la matriz y muestra nombre, total de horas y clasificación."""
    print("=" * 62)
    print("        INFORME DE HORAS TRABAJADAS POR SEMANA")
    print("=" * 62)
    print(f"{'Recurso':<18}{'Total horas':<14}{'Clasificación':<18}")
    print("-" * 62)

    for fila in matriz:                          # recorre cada recurso
        nombre = fila[0]
        horas_diarias = fila[1:]                 # Lunes a Viernes
        total, clasificacion = calcular_jornada(horas_diarias)
        print(f"{nombre:<18}{total:<14}{clasificacion:<18}")

    print("=" * 62)


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
def main():
    # Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    horas_equipo = [
        ["Ana Gómez",     9, 9, 8, 10, 9],   # 45 -> Sobretiempo
        ["Carlos Pérez",  8, 8, 8, 8, 8],    # 40 -> Horario estándar (no excede)
        ["Laura Rojas",   7, 8, 6, 7, 8],    # 36 -> Horario estándar
        ["Miguel Torres", 10, 9, 9, 8, 7],   # 43 -> Sobretiempo
    ]

    mostrar_informe(horas_equipo)


main()
