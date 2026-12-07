# Nombre: Juan David Rosado Lopez
# Carrera: Ingeniería de Sistemas
# Universidad: UNAD Zona Caribe - ZCAR CCAV Puerto Colombia
# Materia: Fundamentos de Programación (213022)
# Grupo: [213022A_2204]
# Actividad: Fase 5 - Evaluación Final POA (Problema 5)

"""
Problema 5:
Una matriz registra las horas trabajadas por un equipo durante la semana con el siguiente formato:
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
Se requiere calcular el total de horas semanales por persona y clasificar su jornada laboral.

Requisitos de desarrollo:
- Matriz:
  Crear una matriz con 4 recursos, registrando las horas trabajadas cada día (valores numéricos).
- Módulos:
  Implementar una función que:
    * Calcule la suma total de horas semanales por recurso.
    * Clasifique la jornada laboral.
- Lógica de negocio:
  * Si el total de horas semanales es mayor a 40, clasificar como "Sobretiempo".
  * Si no excede el umbral, clasificar como "Horario estándar".
- Salida:
  Mostrar el nombre de cada recurso, el total de horas semanales trabajadas y la clasificación de su jornada.
"""




def leer_hora_valida(dia, nombre_trabajador):
    """
    Solicita al usuario las horas trabajadas en un día específico
    y valida que sea un número mayor o igual a 0.
    """
    while True:
        try:
            horas = float(input(f"  - Horas del {dia} para {nombre_trabajador}: "))
            if horas < 0:
                print("    [!] Error: las horas no pueden ser negativas. Intenta de nuevo.")
            else:
                return horas
        except ValueError:
            print("    [!] Error: ingresa un valor numérico válido (ej. 8 o 8.5).")


def crear_matriz_recursos(cantidad_recursos=4):
    """
    Construye una matriz con 'cantidad_recursos' filas.
    Formato de cada fila: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    """
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    matriz = []

    print(f"\n=== Registro de horas semanales ({cantidad_recursos} Trabajadores) ===")
    for i in range(1, cantidad_recursos + 1):
        while True:
            nombre = input(f"\nNombre del trabajador #{i}: ").strip()
            if nombre:
                break
            print("  [!] El nombre no puede estar vacío.")

        fila = [nombre]
        for dia in dias:
            horas_dia = leer_hora_valida(dia, nombre)
            fila.append(horas_dia)

        matriz.append(fila)

    return matriz


def evaluar_trabajador(trabajador):
    """
    Calcula el total de horas semanales de un trabajador y clasifica su jornada.
    - Total > 40  -> 'Sobretiempo'
    - Total <= 40 -> 'Horario estándar'
    """
    nombre = trabajador[0]
    horas_semanales = trabajador[1:] #Comenzar a contar apartir de los dias de la semana

    total_horas = 0.0
    for hora in horas_semanales:
        total_horas += hora

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    # Redondeo limpio para evitar decimales largos tipo 43.50000000000001
    total_horas = round(total_horas, 2)
    return nombre, total_horas, clasificacion


def mostrar_reporte(matriz):
    """
    Muestra en consola el resumen de cada trabajador: nombre, total de horas y clasificación.
    """
    print("\n" + "=" * 62)
    print(f"{'TRABAJADOR':<18} {'TOTAL HORAS':<15} {'CLASIFICACIÓN':<25}")
    print("=" * 62)

    for trabajador in matriz:
        nombre, total_horas, clasificacion = evaluar_trabajador(trabajador)
        print(f"{nombre:<18} {total_horas:<15} {clasificacion:<25}")

    print("=" * 62)


def main():
    matriz_horas = crear_matriz_recursos(4)
    mostrar_reporte(matriz_horas)


if __name__ == "__main__":
    main()
