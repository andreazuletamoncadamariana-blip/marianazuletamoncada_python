# Pedir precio del producto
precio = float(input("Ingrese el precio: "))
# Si el precio supera los 100 aplicar descuento
if precio > 100:
    descuento = precio * 0.10 # Calcular el 10%
    precio_final = precio - descuento # Restar el descuento
    print(f"Descuento aplicado. Total: {precio_final}")
# Si no es mayor a 100, no hay descuento
else:
    print(f"Sin descuento. Total: {precio}")