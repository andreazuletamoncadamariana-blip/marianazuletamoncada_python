# Pedir datos de acceso
user = input("Usuario: ")
pw = input("Contraseña: ")
# Verificar si coinciden con los valores requeridos
if user == "admin" and pw == "12345":
    print("Acceso concedido")
else:
    print("Acceso denegado")