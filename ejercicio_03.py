# Pedir dos números
n1 = float(input("Primer número: "))
n2 = float(input("Segundo número: "))
# Comparar si el primero es mayor al segundo
if n1 > n2:
    print(f"{n1} es el mayor")
# Comparar si el segundo es mayor al primero
elif n2 > n1:
    print(f"{n2} es el mayor")
# Si no se cumplen, son iguales
else:
    print ("Ambos números son iguales")