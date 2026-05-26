# ==========================================
# PROBLEMA 2: Gestión de precios de menú
# ==========================================

# Matriz: [Nombre, Categoría, Precio Base]
menu = [
    ["Arroz", "Comida", 12000],
    ["Pepino", "Verdura", 3000],
    ["Ensalada", "Saludable", 8000],
    ["Torta", "Postre", 15000]
]

# Parámetros de promoción
categoria_objetivo = "Comida"
umbral_precio = 10000
descuento = 0.15


# ==========================================
# FUNCIÓN PARA CALCULAR PRECIO FINAL
# ==========================================
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base
    return precio_final


# ==========================================
# PROCESO PRINCIPAL
# ==========================================
print("REPORTE DE PRODUCTOS DEL MENÚ\n")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio base:", precio_base)
    print("Precio final:", round(precio_final, 2))
    print("----------------------------------")