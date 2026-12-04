"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA

Problema 4: Conteo de títulos populares y actuales en una videoteca digital

Una videoteca digital almacena su catálogo en una matriz con el formato:
[Título, Año de lanzamiento, Calificación (1 a 10), Género]

El programa cuenta cuántos títulos cumplen SIMULTÁNEAMENTE dos criterios:
  - Calificación >= umbral de calificación definido
  - Año de lanzamiento >= año límite establecido

Estudiante: Johan Andrés Drada Morales
"""


def contar_titulos_populares_y_actuales(catalogo, umbral_calificacion, anio_limite):
    """
    Cuenta cuántos títulos del catálogo cumplen, al mismo tiempo:
      - Calificación mayor o igual al umbral definido.
      - Año de lanzamiento mayor o igual al año límite establecido.

    Parámetros:
        catalogo (list): lista de listas con el formato
                          [titulo, anio, calificacion, genero]
        umbral_calificacion (float): calificación mínima exigida
        anio_limite (int): año mínimo exigido

    Retorna:
        int: cantidad de títulos que cumplen ambos criterios a la vez
    """
    contador = 0

    for titulo_info in catalogo:
        titulo, anio, calificacion, genero = titulo_info

        cumple_calificacion = calificacion >= umbral_calificacion
        cumple_anio = anio >= anio_limite

        if cumple_calificacion and cumple_anio:
            contador += 1

    return contador


def mostrar_catalogo(catalogo):
    """Imprime el catálogo completo en forma de tabla simple."""
    print(f"{'Título':<28}{'Año':<8}{'Calif.':<10}{'Género':<15}")
    print("-" * 61)
    for titulo, anio, calificacion, genero in catalogo:
        print(f"{titulo:<28}{anio:<8}{calificacion:<10}{genero:<15}")
    print()


def main():
    # Matriz de catálogo: al menos 7 títulos, formato
    # [Título, Año de lanzamiento, Calificación (1-10), Género]
    catalogo = [
        ["El origen del tiempo",    2022, 8.5, "Ciencia ficción"],
        ["Risas sin fin",           2015, 6.2, "Comedia"],
        ["Sombra eterna",          2023, 7.8, "Terror"],
        ["Amor en Bogotá",          2019, 5.9, "Drama"],
        ["Velocidad extrema",      2024, 9.1, "Acción"],
        ["El último vuelo",        2010, 7.0, "Aventura"],
        ["Misterio en la niebla",  2021, 8.0, "Suspenso"],
    ]

    # Criterios de popularidad y actualidad (se pueden ajustar)
    umbral_calificacion = 7.5
    anio_limite = 2020

    print("=== Catálogo de la videoteca digital ===\n")
    mostrar_catalogo(catalogo)

    cantidad = contar_titulos_populares_y_actuales(
        catalogo, umbral_calificacion, anio_limite
    )

    print("=== Reporte de títulos populares y actuales ===")
    print(f"Criterios aplicados: calificación >= {umbral_calificacion} "
          f"y año de lanzamiento >= {anio_limite}")
    print(f"Número total de títulos que cumplen ambos criterios: {cantidad}")


if __name__ == "__main__":
    main()
