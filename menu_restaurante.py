CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 25000
DESCUENTO = 0.15

menu = [
    ["Ensalada Caprese", "Entradas", 18000],
    ["Nachos con queso", "Entradas", 22000],
    ["Bandeja paisa", "Platos fuertes", 38000],
    ["Pechuga a la plancha", "Platos fuertes", 32000],
    ["Hamburguesa clásica", "Platos fuertes", 24000],
    ["Limonada de coco", "Bebidas", 12000],
    ["Tres leches", "Postres", 15000],
]


def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - DESCUENTO)
    return precio_base


def main():
    print("=" * 66)
    print("  PROMOCIÓN DEL MENÚ")
    print(
        f"  Categoría objetivo: {CATEGORIA_OBJETIVO} | "
        f"Precio base mayor a: ${UMBRAL_PRECIO:,.0f} | "
        f"Descuento: {DESCUENTO * 100:.0f} %"
    )
    print("=" * 66)
    print(f"{'Producto':<24}{'Precio base':>14}{'Precio final':>16}  Promo")
    print("-" * 66)

    for producto in menu:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(
            categoria, precio_base, CATEGORIA_OBJETIVO, UMBRAL_PRECIO
        )
        promo = "Sí" if precio_final < precio_base else "No"

        print(
            f"{nombre:<24}{'$' + format(precio_base, ',.0f'):>14}"
            f"{'$' + format(precio_final, ',.0f'):>16}  {promo}"
        )

    print("=" * 66)


if __name__ == "__main__":
    main()
