# PSEUDOCODIGO
# Inicio
# suma = 0
# Para i desde 1 hasta 5 hacer
#     Leer nota
#     suma = suma + nota
# FinPara
# promedio = suma / 5
# Mostrar promedio
# Fin
#fecha de creacion: 7/03/2026 

suma = 0

for i in range(5):
    nota = float(input("Ingrese una nota: "))
    suma += nota

promedio = suma / 5
print("El promedio es:", promedio)  