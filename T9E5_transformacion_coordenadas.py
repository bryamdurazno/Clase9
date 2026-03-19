import math

# Coordenadas
coordenadas = [[1,2],[3,1],[2,4],[4,3]]
print(f"\nCoordenadas originales: \n{coordenadas}")

# Valor de rotación 
angulo_rotacion = math.radians(90)
rotacion = [[math.cos(angulo_rotacion), -math.sin(angulo_rotacion)],
            [math.sin(angulo_rotacion),  math.cos(angulo_rotacion)]]

# Aplicar transformación
coordenadas_rotadas = []
for (x,y) in coordenadas:
    coordenada_x_nueva = x*rotacion[0][0] + y*rotacion[0][1]
    coordenada_y_nueva = x*rotacion[1][0] + y*rotacion[1][1]
    coordenadas_rotadas.append([round(coordenada_x_nueva,0), round(coordenada_y_nueva,0)])

print(f"\nNuevas coordenadas: \n{coordenadas_rotadas}")
