# Ingresar datos básicos
nombre = input("Nombre del empleado: ")
horas = float(input("Horas laboradas: "))
precio_hora = float(input("Precio por hora: "))

# Si trabajó 40 horas o menos
if horas <= 40:
    salario = horas * precio_hora
# Si trabajó más de 40 horas
else:
    horas_normales = 40
    horas_extra = horas - 40
    # Calcular pago normal + pago extra al doble
    salario = (horas_normales * precio_hora) + (horas_extra * precio_hora * 2)

print(f"Empleado: {nombre}. Salario total: {salario}")