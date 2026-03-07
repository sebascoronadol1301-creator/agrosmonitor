# PSEUDOCODIGO
# Inicio
# Leer N
# suma = 0
# Para i desde 1 hasta N hacer
#     suma = suma + i
# FinPara
# Mostrar suma
# Fin
#fecha de creacion: 7/03/2026 

N = int(input("Ingrese un numero: "))
suma = 0

for i in range(1, N + 1):
    suma = suma + i

print("La suma es:", suma)