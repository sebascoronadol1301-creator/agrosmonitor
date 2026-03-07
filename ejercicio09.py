# PSEUDOCODIGO
# Inicio
# positivos = 0
# negativos = 0
# ceros = 0
# Para i desde 1 hasta 10 hacer
#     Leer numero
#     Si numero > 0 entonces
#         positivos = positivos + 1
#     Sino si numero < 0 entonces
#         negativos = negativos + 1
#     Sino
#         ceros = ceros + 1
# FinPara
# Mostrar positivos, negativos y ceros
# Fin
#fecha de creacion: 7/03/2026 

positivos = 0
negativos = 0
ceros = 0

for i in range(10):
    numero = float(input("Ingrese un numero: "))

    if numero > 0:
        positivos += 1
    elif numero < 0:
        negativos += 1
    else:
        ceros += 1

print("Positivos:", positivos)
print("Negativos:", negativos)
print("Ceros:", ceros)