# PSEUDOCODIGO
# Inicio
# Leer palabra
# contador = 0
# Para cada letra en palabra hacer
#     Si letra es vocal entonces
#         contador = contador + 1
# FinSi
# FinPara
# Mostrar contador
# Fin
#fecha de creacion: 7/03/2026 

palabra = input("Ingrese una palabra: ")
contador = 0

for letra in palabra:
    if letra in "aeiouAEIOU":
        contador += 1

print("Cantidad de vocales:", contador)