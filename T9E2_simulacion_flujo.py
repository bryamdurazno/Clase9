import random

# Datos iniciales
matriz = [
    [
        [
            [random.random(), random.random()*100, random.random()*10]
            for z in range(3)
        ] for y in range(3)
    ] for x in range(3)
]

print("Datos originales:")
for x in range(3):
    for y in range(3):
        print([matriz[x][y][z][0] for z in range(3)])
    print()

# calculo de la presion del fluido
calculo_fluido = [[[matriz[x][y][z][:] for z in range(3)] for y in range(3)] for x in range(3)]

# calculo de la presion
vecinos = []
for i in range(0,3):
    for j in range(0,3):
        for k in range(0,3):
            vecinos.append(matriz[i][j][k][0])

calculo_fluido[1][1][1][0] = sum(vecinos) / len(vecinos)

print("La presión generada en la posicion [1][1][1] de la matriz:", calculo_fluido[1][1][1][0])
