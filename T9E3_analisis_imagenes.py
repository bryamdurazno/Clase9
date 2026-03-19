import random

# Valores iniciales
DIMENSION = 5
imagen3D = [[[random.randint(0,255) for z in range(DIMENSION)] for y in range(DIMENSION)] for x in range(DIMENSION)]

print("Capa original:")
for fila in imagen3D:
    print([fila[j][2] for j in range(DIMENSION)])

# Copia para suavizado
copia_imagen = imagen3D

# calculo para generar el filtro
for z in range(DIMENSION):
    for i in range(1,4):
        for j in range(1,4):
            filtro = []
            for dx in [-1,0,1]:
                for dy in [-1,0,1]:
                    filtro.append(imagen3D[i+dx][j+dy][z])
            copia_imagen[i][j][z] = sum(filtro)//len(filtro)

print("\nCapa suavizada:")
for fila in copia_imagen:
    print([fila[j][2] for j in range(DIMENSION)])
