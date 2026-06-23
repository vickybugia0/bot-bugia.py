# Importar las librerías necesarias
import random
import datetime

# --- DATOS ORIGINALES ---

# DATOS USUARIOS
usuarios = [{'Nombre': 'Marcelo', 'Apellido': 'Cortés', 'Dni': 26344067, 'Cuenta': '409662-9',
'FacturasAdeudadas': [{'Servicio': 'Electricidad', 'Vencimiento': '25-02-2023', 'Valor': 2747},
{'Servicio': 'Telefonía Móvil', 'Vencimiento': '16-02-2023', 'Valor': 2174}], 'Saldo': 3790},
{'Nombre': 'Shelby', 'Apellido': 'Roberts', 'Dni': 38729016, 'Cuenta': '406417-6',
'FacturasAdeudadas': [{'Servicio': 'Agua', 'Vencimiento': '22-02-2023', 'Valor': 5870}], 'Saldo': 27545},
{'Nombre': 'Rigoberto', 'Apellido': 'Rey', 'Dni': 13656095, 'Cuenta': '402331-3',
'FacturasAdeudadas': [{'Servicio': 'Agua', 'Vencimiento': '22-02-2023', 'Valor': 4045},
{'Servicio': 'Internet', 'Vencimiento': '16-02-2023', 'Valor': 2171}], 'Saldo': 29908},
{'Nombre': 'Luz', 'Apellido': 'Fernández', 'Dni': 32812712, 'Cuenta': '402246-1',
'FacturasAdeudadas': [{'Servicio': 'Electricidad', 'Vencimiento': '23-01-2023', 'Valor': 5271}], 'Saldo': 18348},
{'Nombre': 'Cecilia', 'Apellido': 'Ferrer', 'Dni': 38338334, 'Cuenta': '401243-1',
'FacturasAdeudadas': [{'Servicio': 'Electricidad', 'Vencimiento': '01-02-2023', 'Valor': 3597},
{'Servicio': 'Internet', 'Vencimiento': '18-02-2023', 'Valor': 1782}], 'Saldo': 17048}]

# DATOS SUCURSALES
sucursales = {
    "Oeste": ["Merlo", "Castelar", "Ramos Mejía"],
    "Norte": ["Martínez", "San Isidro", "Vicente López"],
    "Sur": ["Quilmes", "Lanús", "Avellaneda"],
    "Caba": ["Belgrano", "Palermo", "Recoleta"]
}


# --- FUNCIONES DEL CHATBOT ---

# FUNCIÓN PARA BUSCAR USUARIO POR DNI
def buscarUsuarioPorDni(nroBuscado):
    print("\nBuscando usuario...")

    for usuario in usuarios:
        if usuario["Dni"] == nroBuscado:
            return usuario

    return None


# FUNCIÓN PARA CONSULTAR EL SALDO
def consultarSaldo(usuario):
    print("\nConsultando saldo...")
    print(f"Saldo disponible: ${usuario['Saldo']}")


# FUNCIÓN PARA CONSULTAR FACTURAS
def consultarFacturas(usuario):
    print("\nConsultando facturas...")

    if len(usuario["FacturasAdeudadas"]) > 0:
        print("\nFacturas vencidas:")

        for factura in usuario["FacturasAdeudadas"]:
            print(f"Servicio: {factura['Servicio']}")
            print(f"Valor: ${factura['Valor']}")
            print("-----------------------")
    else:
        print("No tiene facturas vencidas.")


# FUNCIÓN PARA PAGAR FACTURAS
def pagarFacturas(usuario):
    print("\nPagando facturas...")

    total = 0

    for factura in usuario["FacturasAdeudadas"]:
        total += factura["Valor"]

    if total == 0:
        print("No tiene facturas pendientes.")
        return

    print(f"Total a pagar: ${total}")

    if usuario["Saldo"] >= total:
        usuario["Saldo"] -= total
        usuario["FacturasAdeudadas"] = []

        print("Pago realizado correctamente.")
        print(f"Nuevo saldo: ${usuario['Saldo']}")
    else:
        print("Saldo insuficiente para realizar el pago.")


# FUNCIÓN PARA CONSULTAR SUCURSALES
def consultarSucursales():
    print("\nSucursales disponibles:")

    for zona, listaSucursales in sucursales.items():
        print(f"\nZona {zona}:")
        for sucursal in listaSucursales:
            print("-", sucursal)


# FUNCIÓN PARA SACAR TURNO
def sacarTurno():
    print("\nObteniendo horarios disponibles...")

    horarios = [
        "09:00",
        "10:00",
        "11:00",
        "14:00",
        "15:00",
        "16:00"
    ]

    turno = random.choice(horarios)

    print(f"Su turno fue asignado para las {turno} hs.")


# --- INTERACCIONES DEL CHATBOT ---

# MENSAJE INICIAL
print("\n**¡Hola! Soy Telmo, tu asistente virtual**")

# SOLICITAR DNI
dni = int(input("\nIngrese su DNI: "))

# BUSCAR USUARIO
usuarioActual = buscarUsuarioPorDni(dni)

if usuarioActual is None:
    print("Usuario no encontrado.")
else:

    # SALUDAR AL USUARIO
    print(f"\n¡Bienvenido/a {usuarioActual['Nombre']}!")

    # BUCLE DEL CHATBOT
    continuar = "SI"

    while continuar == "SI":

        opcion = input("""
Ingrese el número de opción que desea:

1. Consultar saldo
2. Consultar facturas de servicios vencidas
3. Pagar facturas
4. Consultar sucursales
5. Solicitar un turno

>>>>>>>>>>>>: """)

        if opcion == "1":
            consultarSaldo(usuarioActual)

        elif opcion == "2":
            consultarFacturas(usuarioActual)

        elif opcion == "3":
            pagarFacturas(usuarioActual)

        elif opcion == "4":
            consultarSucursales()

        elif opcion == "5":
            sacarTurno()

        else:
            print("Opción incorrecta.")

        continuar = input(
            "\n¿Desea realizar otra operación? (SI/NO): "
        ).upper()

# MENSAJE FINAL
print("\n**¡Gracias por utilizar el servicio de autogestión!**")