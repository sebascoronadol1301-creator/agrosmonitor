#Inicio 
# Leer numero 
# Para i desde 1 hasta 10 hacer 
# resultado = numero * i
#  Mostrar numero "x" i "=" resultado 
# FinPara 
# Fin
numero = int(input("Ingrese un número: "))

for i in range(1, 11):
    resultado = numero * i
    print(numero, "x", i, "=", resultado)