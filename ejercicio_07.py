# Pedir la nota
nota = float(input("Ingrese la nota: "))
# Si es menor a 3, reprobado
if nota < 3:
    print("Reprobado")
# Si está entre 3 y 4 (inclusive), aprobado
elif 3 <= nota <= 4:
    print("Aprobado")
# Si es mayor a 4, excelente
else:
    print("Excelente")