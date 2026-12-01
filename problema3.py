"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Problema 3: Control de inventario y cálculo de reabastecimiento.

Formato de cada fila en la matriz:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
"""


def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Determina la cantidad exacta a pedir para un artículo.
    - Si stock_actual < stock_minimo: retorna (stock_minimo - stock_actual).
    - En caso contrario: retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_lista_reabastecimiento(inventario: list) -> None:
    """
    Recorre la matriz de inventario y muestra el nombre de cada artículo,
    su stock actual, su stock mínimo y la cantidad exacta a solicitar.
    """
    print("--- LISTA DE REABASTECIMIENTO DE INVENTARIO ---")
    for fila in inventario:
        _, nombre_articulo, stock_actual, stock_minimo = fila
        cantidad_a_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(
            f"Artículo: {nombre_articulo} | "
            f"Stock actual: {stock_actual} | "
            f"Stock mínimo: {stock_minimo} | "
            f"Cantidad a pedir: {cantidad_a_pedir}"
        )


def main() -> None:
    # Matriz con al menos 5 artículos
    inventario = [
        ["COD-01", "Cuaderno argollado", 4, 10],
        ["COD-02", "Lápiz HB", 25, 15],
        ["COD-03", "Borrador de nata", 3, 8],
        ["COD-04", "Resaltador amarillo", 12, 12],
        ["COD-05", "Carpeta tamaño oficio", 5, 9],
    ]

    mostrar_lista_reabastecimiento(inventario)


if __name__ == "__main__":
    main()
    