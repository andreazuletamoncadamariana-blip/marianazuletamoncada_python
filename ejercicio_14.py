# Definir datos correctos e inicializar intentos
usuario_real = "admin"
clave_real = "12345"
intentos = 0

# Bucle que se repite mientras no supere los 3 intentos
while intentos < 3:
    u = input("Usuario: ")
    c = input("Clave: ")
    # Validar si son correctos
    if u == usuario_real and c == clave_real:
        print("Bienvenido al sistema")
        break # Romper el ciclo si entra con éxito
    else:
        intentos += 1 # Sumar un fallo
        print(f"Error. Intento {intentos} de 3")

# Si se agotaron los intentos mostrar bloqueo
if intentos == 3:
    print("Usuario bloqueado")