# Pedir los tres lados
l1 = float(input("Lado 1: "))
l2 = float(input("Lado 2: "))
l3 = float(input("Lado 3: "))
# Un triángulo es válido si la suma de dos lados es mayor al tercero
if (l1 + l2 > l3) and (l1 + l3 > l2) and (l2 + l3 > l1):
    print("Forman un triángulo")
else:
    print("No forman un triángulo")