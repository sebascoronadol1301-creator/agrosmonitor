# PSEUDOCODIGO
# Inicio
# Leer N
# total = 0
# Para i desde 1 hasta N hacer
#     Leer precio
#     total = total + precio
# FinPara
# Mostrar total
# Fin
#fecha de creacion: 7/03/2026 

N = int(input("Cuantos productos ingresara?: "))
total = 0

for i in range(N):
    precio = float(input("Ingrese el precio del producto: "))
    total += precio

print("Total a pagar:", total)