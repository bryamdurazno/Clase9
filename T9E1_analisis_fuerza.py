# Datos matriz
matriz = [
    [10, -5,  0],
    [ 0, 15, -5],
    [20,  0, 10]
]

print("Datos iniciales de la matriz:")
for fila in matriz:
    print(fila)

# suma de reacciones en filas
reaccion_filas = [sum(fila) for fila in matriz]

# suma de reaccion en columnas
reaccion_columnas = [sum(matriz[i][j] for i in range(3)) for j in range(3)]

# Total
reaccion_total = sum(reaccion_filas)

print("\nReacción en filas:", reaccion_filas)
print("Reacción en columnas:", reaccion_columnas)
print("Reacción total:", reaccion_total)
