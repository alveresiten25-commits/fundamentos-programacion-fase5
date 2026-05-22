# ==============================================================================
# FASE 5 - EVALUACIÓN FINAL POA - FUNDAMENTOS DE PROGRAMACIÓN
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA (UNAD)
# 
# PROBLEMA 5: Registro y clasificación de horas trabajadas por un equipo.
# ESTUDIANTE: Elver Rodelo Pardo
# CURSO: Fundamentos de Programación (Código: 213022)
# ==============================================================================

def clasificar_jornada(total_horas, umbral=40):
    """
    Función (módulo) encargada de calcular la clasificación de la jornada
    y retornar si el recurso excede las horas estándar.
    Lógica de negocio:
    - "Sobretiempo" si total_horas > 40
    - "Horario Estándar" en caso contrario.
    """
    if total_horas > umbral:
        return "Sobretiempo"
    else:
        return "Horario Estándar"


def procesar_horas_equipo(matriz_recursos):
    """
    Módulo principal encargado de iterar sobre la matriz de datos,
    calcular la suma de horas semanales por recurso y mostrar el informe final.
    """
    print("\n" + "="*60)
    print("        INFORME DE COMPROMISO Y JORNADA SEMANAL")
    print("="*60)
    print(f"{'Nombre del Recurso':<20} | {'Total Horas':<12} | {'Clasificación':<16}")
    print("-"*60)
    
    # Iteración sobre la matriz de datos
    for recurso in matriz_recursos:
        nombre = recurso[0]
        # Sumamos los valores numéricos correspondientes a los días de la semana
        # lunes (índice 1), martes (índice 2), miércoles (índice 3), jueves (índice 4), viernes (índice 5)
        horas_semanales = sum(recurso[1:])
        
        # Uso del módulo de clasificación según la lógica de negocio
        clasificacion = clasificar_jornada(horas_semanales)
        
        # Impresión formateada de los resultados
        print(f"{nombre:<20} | {horas_semanales:<12.1f} | {clasificacion:<16}")
        
    print("="*60 + "\n")


def main():
    # DATOS INICIALES: Matriz con 4 recursos y horas trabajadas por día (valores numéricos)
    # Estructura: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_recursos = [
        ["Juan Pérez", 8.0, 9.0, 8.0, 8.5, 8.0],      # Total: 41.5 (Sobretiempo)
        ["María López", 8.0, 8.0, 7.5, 8.0, 8.0],     # Total: 39.5 (Horario Estándar)
        ["Elver Rodelo", 10.0, 9.5, 8.5, 9.0, 9.0],   # Total: 46.0 (Sobretiempo)
        ["Ana Martínez", 6.0, 7.0, 8.0, 5.5, 6.0]     # Total: 32.5 (Horario Estándar)
    ]
    
    # Ejecución del módulo de procesamiento
    procesar_horas_equipo(matriz_recursos)


if __name__ == "__main__":
    main()
