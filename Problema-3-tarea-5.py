"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Actividad: Fase 5 - Evaluación Final POA
Descripción: Herramienta de control y cálculo de reabastecimiento de inventario.
"""


def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta de unidades a solicitar para un artículo.

    Parámetros:
        stock_actual (int): Cantidad disponible actualmente en inventario.
        stock_minimo (int): Umbral mínimo requerido en inventario.

    Retorna:
        int: Unidades a pedir (0 si el stock actual cubre el mínimo).
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_reporte_reabastecimiento(matriz_inventario: list) -> None:
    """
    Recorre la matriz de inventario e imprime el reporte de artículos
    y la cantidad exacta que debe solicitarse de cada uno.
    """
    print("=" * 58)
    print(f"{'ARTÍCULO':<30} | {'CANTIDAD A PEDIR':>20}")
    print("=" * 58)

    # Estructura repetitiva para recorrer cada registro de la matriz
    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"{nombre:<30} | {cantidad_pedir:>15} unid.")

    print("=" * 58)


def main():
    # Matriz de inventario: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 12, 20],
        ["ART-002", "Mouse Óptico Inalámbrico", 35, 30],
        ["ART-003", "Monitor LED 24 Pulgadas", 8, 15],
        ["ART-004", "Cable HDMI 2.0 (2m)", 50, 50],
        ["ART-005", "Disco Sólido SSD 1TB", 4, 10],
        ["ART-006", "Memoria RAM DDR4 16GB", 18, 12],
    ]

    print("\nSISTEMA DE CONTROL DE INVENTARIO - REABASTECIMIENTO\n")
    generar_reporte_reabastecimiento(inventario)


# Punto de entrada del programa
if __name__ == "__main__":
    main()