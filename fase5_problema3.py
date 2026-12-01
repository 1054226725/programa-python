# Fase 5 - Evaluacion Final POA
# Problema 3: Inventario
# Estudiante: Cristian Alexander Manrique Sepulveda
# Grupo: 213022_424

# matriz de inventario
# [codigo, nombre, stock actual, stock minimo]
inventario = [
    ["A01", "Cuadernos", 20, 50],
    ["A02", "Lapiceros", 100, 80],
    ["A03", "Borradores", 15, 30],
    ["A04", "Reglas", 40, 40],
    ["A05", "Marcadores", 5, 25],
    ["A06", "Carpetas", 60, 35]
]


# funcion que calcula la cantidad a pedir
def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        pedir = stock_minimo - stock_actual
    else:
        pedir = 0
    return pedir


# mostrar el reporte
print("===== REPORTE DE REABASTECIMIENTO =====")
print("")

for i in range(len(inventario)):
    nombre = inventario[i][1]
    actual = inventario[i][2]
    minimo = inventario[i][3]

    pedir = cantidad_a_pedir(actual, minimo)

    print("Articulo:", nombre)
    print("Cantidad a pedir:", pedir)
    print("-------------------------------")

print("Fin del reporte")
