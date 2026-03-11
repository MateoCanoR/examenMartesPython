# Sistema de registro y login con manejo de usuarios de servicio

import random

usuarios = []  # Lista de diccionarios para los usuarios registrados (correo, password)
usuarios_servicio = []  # Lista de diccionarios del servicio con 10 elementos


def registrar_usuario():
    correo = input("Ingrese correo: ")
    password = input("Ingrese password: ")
    usuarios.append({"correo": correo, "password": password})
    print("Usuario registrado con éxito.\n")


def login():
    if not usuarios:
        print("No hay usuarios registrados. Por favor registrese primero.")
        return False
    intentos = 3
    while intentos > 0:
        correo = input("Correo: ")
        password = input("Password: ")
        # buscar en la lista usuarios
        for u in usuarios:
            if u["correo"] == correo and u["password"] == password:
                print("Login exitoso\n")
                return True
        intentos -= 1
        if intentos > 0:
            print(f"Credenciales incorrectas. Intentos restantes: {intentos}")
        else:
            print("Cuenta bloqueada temporalmente")
            exit(0)
    return False


def crear_usuarios_servicio():
    # crea 10 diccionarios
    for i in range(1, 11):
        consumos = [round(random.uniform(50, 500), 2) for _ in range(30)]
        estado = random.choice(["ACTIVO", "SUSPENDIDO"])
        usuarios_servicio.append({
            "id": i,
            "nombre": f"Usuario{i}",
            "documento": f"DOC{i:03d}",
            "estrato": random.randint(1, 6),
            "consumoEnergetico": consumos,
            "estado": estado,
        })


def mostrar_menu_principal():
    while True:
        print("\nMenu principal")
        print("1. Gestionar usuarios del servicio")
        print("2. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            gestionar_usuarios_servicio()
        elif opcion == "2":
            print("Saliendo...")
            exit(0)
        else:
            print("Opción inválida")


def gestionar_usuarios_servicio():
    while True:
        print("\nGestionar usuarios del servicio")
        print("1. Mostrar usuarios")
        print("2. Ordenar por consumo de menor a mayor")
        print("3. Volver")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            mostrar_usuarios_servicio()
        elif opcion == "2":
            ordenar_por_consumo()
        elif opcion == "3":
            break
        else:
            print("Opción inválida")


def mostrar_usuarios_servicio():
    for u in usuarios_servicio:
        print(f"ID: {u['id']}, Nombre: {u['nombre']}, Estrato: {u['estrato']}, Estado: {u['estado']}, Consumo total: {sum(u['consumoEnergetico']):.2f}")


def ordenar_por_consumo():
    # ordenar de menor a mayor por la suma del consumo energético
    usuarios_servicio.sort(key=lambda u: sum(u['consumoEnergetico']))
    print("Usuarios ordenados por consumo (menor a mayor).")


def main():
    # flujo principal encapsulado en una función
    print("Sistema de Registro/Login")
    while True:
        print("\n1. Registrar usuario")
        print("2. Login")
        print("3. Salir")
        opt = input("Seleccione opción: ")
        if opt == "1":
            registrar_usuario()
        elif opt == "2":
            if login():
                # crear usuarios_servicio si no existe
                if not usuarios_servicio:
                    crear_usuarios_servicio()
                mostrar_menu_principal()
        elif opt == "3":
            print("Adiós")
            break
        else:
            print("Opción inválida")


# inicio del programa
main()
