# Matriz del menú del restaurante
# [Nombre del Producto, Categoría, Precio Base]

menu_restaurante = [
    ["Hamburguesa", "Comida Rápida", 18000],
    ["Pizza", "Comida Rápida", 25000],
    ["Ensalada César", "Saludable", 15000],
    ["Jugo Natural", "Bebida", 8000],
    ["Salmón a la Plancha", "Plato Fuerte", 35000],
    ["Pasta Alfredo", "Plato Fuerte", 28000]
]

# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Aplica un 15% de descuento si:
    - El producto pertenece a la categoría objetivo
    - El precio base es mayor al umbral definido
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


# Configuración de la promoción
categoria_objetivo = "Plato Fuerte"
umbral_precio = 20000

# Mostrar resultados
print("MENÚ DEL RESTAURANTE CON PROMOCIÓN")
print("-" * 50)

for producto in menu_restaurante:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        categoria,
        precio_base,
        categoria_objetivo,
        umbral_precio
    )

    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base:,.0f}")
    print(f"Precio Final: ${precio_final:,.0f}")
    print("-" * 50)
