def calcular_reabastecimiento(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.
    Si el stock actual es menor al mínimo, calcula la diferencia.
    De lo contrario, retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_informe_inventario(matriz_inventario):
    """
    Recorre la matriz de inventario, calcula el pedido de cada artículo
    y muestra el reporte final en consola.
    """
    print("=" * 55)
    print("       INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)
    print(f"{'ARTÍCULO':<30} | {'CANTIDAD A PEDIR':>18}")
    print("-" * 55)

    for articulo in matriz_inventario:
        # Desempaquetamos los datos de cada fila según el formato exigido
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Llamamos a la función modular para aplicar la lógica de negocio
        cantidad_pedir = calcular_reabastecimiento(stock_actual, stock_minimo)

        print(f"{nombre:<30} | {cantidad_pedir:>12} unidades")

    print("=" * 55)


# --- BLOQUE PRINCIPAL ---
if __name__ == "__main__":
    # Matriz con 6 artículos (supera el mínimo de 5 exigido)
    # Formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado Mecánico RGB", 8, 15],
        ["ART-002", "Mouse Inalámbrico", 25, 20],
        ["ART-003", "Monitor 24 Pulgadas", 4, 10],
        ["ART-004", "Cable HDMI 2.0", 30, 30],
        ["ART-005", "Memoria USB 64GB", 12, 25],
        ["ART-006", "Audífonos Diadema", 18, 12],
    ]

    # Ejecución del programa
    generar_informe_inventario(inventario)
