# Fundamentos de Programación (213022) - Fase 5 - Problema 2
# Promoción en el menú de un restaurante

# Constantes de la promoción
CATEGORIA_OBJETIVO = "Plato fuerte"
UMBRAL_PRECIO = 25000
PORCENTAJE_DESCUENTO = 15

# Matriz: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Bandeja paisa", "Plato fuerte", 32000],
    ["Churrasco", "Plato fuerte", 38000],
    ["Arroz con pollo", "Plato fuerte", 22000],
    ["Empanadas", "Entrada", 9000],
    ["Limonada de coco", "Bebida", 11000],
    ["Tres leches", "Postre", 12000],
    ["Picada para dos", "Entrada", 42000],
]


def calcular_precio_final(categoria, precio_base):
    """Función: devuelve el precio final de un producto."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        descuento = precio_base * PORCENTAJE_DESCUENTO / 100
        return precio_base - descuento
    return precio_base


def mostrar_informe(matriz):
    """Procedimiento: recorre la matriz e imprime el informe."""
    print("PROMOCIÓN DEL RESTAURANTE")
    print("Categoría en promoción:", CATEGORIA_OBJETIVO)
    print("Precio base mayor a: $", UMBRAL_PRECIO)
    print("Descuento:", PORCENTAJE_DESCUENTO, "%")
    print("-" * 52)
    print(f"{'Producto':<20}{'Precio base':>14}{'Precio final':>16}")
    print("-" * 52)

    for fila in matriz:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]
        precio_final = calcular_precio_final(categoria, precio_base)
        print(f"{nombre:<20}{precio_base:>14.0f}{precio_final:>16.0f}")

    print("-" * 52)


# Programa principal
mostrar_informe(menu)
