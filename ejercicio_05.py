# Pedir número por teclado
n = float(input("Ingrese un número: "))
# Verificar si es mayor a cero
if n > 0:
    print("Es positivo")
# Verificar si es menor a cero
elif n < 0:
    print("Es negativo")
# Si no es ninguna de las anteriores, es cero
else:
    print("Es cero")