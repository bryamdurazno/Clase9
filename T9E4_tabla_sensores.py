import random

# Valores iniciales
DIMENSION = 5
VALOR_DESVIACION = 0.5
# Matriz 5x5
matriz = [[random.randint(10,50) for j in range(DIMENSION)] for i in range(DIMENSION)]

print("\nDatos sensores")
for fila in matriz:
    print(fila)

# calculo de promedio y desviación por columna
promedio_columna = []
desviacion_columna = []
for j in range(DIMENSION):
    columna = [matriz[i][j] for i in range(DIMENSION)]
    promedio = sum(columna)/DIMENSION
    promedio_columna.append(round(promedio,2))
    desviacion = (sum((x-promedio)**2 for x in columna)/DIMENSION)**VALOR_DESVIACION
    desviacion_columna.append(round(desviacion,2))

# calculo de promedio y desviación por fila
promedio_fila = []
desviacion_fila = []
for fila in matriz:
    promedio = sum(fila)/DIMENSION
    promedio_fila.append(round(promedio,2))
    desviacion = (sum((x-promedio)**2 for x in fila)/DIMENSION)**VALOR_DESVIACION
    desviacion_fila.append(round(desviacion,2))

print(f"\nPromedios por columna: \n{promedio_columna}")
print(f"\nDesviaciones por columna: \n{desviacion_columna}")
print(f"\nPromedios por fila: \n{promedio_fila}" )
print(f"\nDesviaciones por fila: \n{desviacion_fila}")
