# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Escuela de Ciencias Básicas, Tecnologías e Ingenierías - ECBTI
# Programa: Ingeniería Multimedia
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 5: Registro de horas trabajadas
# Estudiante: Yesid Armando Zapata
# Grupo: 213022_196
# Tutora: Haddy Yised Moreno Agualimpia
# Fecha: 5 de diciembre de 2026
# ==============================================================================

def evaluar_jornada(horas_diarias):
    """
    Calcula la suma total de horas semanales de un recurso y clasifica su jornada.

    Parámetros:
        horas_diarias (list): Lista numérica con las horas trabajadas de lunes a viernes.

    Retorna:
        tuple: (total_horas, clasificacion)
    """
    total_horas = 0

    # Estructura repetitiva para acumular las horas trabajadas durante la semana
    for horas in horas_diarias:
        total_horas += horas

    # Estructura condicional para clasificar la jornada laboral
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def main():
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Carlos Pérez", 8, 8, 9, 8, 9],      # Total: 42 h -> Sobretiempo
        ["Laura Gómez", 8, 8, 8, 8, 8],       # Total: 40 h -> Horario estándar
        ["Andrés Silva", 9, 10, 8, 9, 8],     # Total: 44 h -> Sobretiempo
        ["María Torres", 7, 8, 7, 8, 6]       # Total: 36 h -> Horario estándar
    ]

    print("=" * 65)
    print("       INFORME SEMANAL DE HORAS TRABAJADAS POR RECURSO")
    print("=" * 65)
    print(f"{'RECURSO':<20} | {'TOTAL HORAS':<15} | {'CLASIFICACIÓN':<20}")
    print("-" * 65)

    # Estructura repetitiva para recorrer cada fila de la matriz
    for fila in matriz_horas:
        nombre = fila[0]
        horas_semana = fila[1:]  # Extrae las horas de lunes a viernes

        total, estado = evaluar_jornada(horas_semana)

        print(f"{nombre:<20} | {total:<15} | {estado:<20}")

    print("=" * 65)


# Punto de entrada del programa
if __name__ == "__main__":
    main()