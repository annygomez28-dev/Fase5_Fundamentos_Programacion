def gestionar_promociones():
    productos = [
        ["Agua", "Bebidas", 5000],
        ["Gaseosa", "Bebidas", 12000],
        ["Jugo natural", "Bebidas", 15000],
        ["Hamburguesa", "Comidas", 18000],
        ["Cafe", "Bebidas", 8000],
        ["Pizza", "Comidas", 25000]
    ]

    categoria_objetivo = "Bebidas"
    precio_minimo = 10000
    descuento = 0.15

    print("===== PROMOCIONES DEL RESTAURANTE =====\n")

    for producto in productos:
        nombre, categoria, precio_base = producto

        if categoria == categoria_objetivo and precio_base > precio_minimo:
            precio_final = precio_base * (1 - descuento)
            estado = "Descuento aplicado"
        else:
            precio_final = precio_base
            estado = "Sin descuento"

        print("Producto:", nombre)
        print("Estado:", estado)
        print("Precio base: $", precio_base)
        print("Precio final: $", round(precio_final, 2))
        print("----------------------------------")

    print("\nPrograma finalizado.")


gestionar_promociones()

while True:
    opcion = input("Escribe SALIR para cerrar el programa: ").strip().upper()
    if opcion == "SALIR":
        break
