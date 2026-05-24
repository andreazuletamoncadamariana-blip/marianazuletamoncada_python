# Ingresar tres números
a = float(input("Número 1: "))
b = float(input("Número 2: "))
c = float(input("Número 3: "))
# Comparar 'a' con los demás, luego 'b' con los demás
if a >= b and a >= c:
    print(f"El mayor es {a}")
elif b >= a and b >= c:
    print(f"El mayor es {b}")
else:
    print(f"El mayor es {c}")