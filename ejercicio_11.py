# Solicitar edad
e = int(input("Ingrese su edad: "))
# Clasificar según los rangos dados
if e < 12:
    print("Es infante")
elif 12 <= e <= 17:
    print("Es adolescente")
else:
    print("Es adulto")