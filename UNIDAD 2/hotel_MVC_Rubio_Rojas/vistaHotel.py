class VistaHotel:
    def mostrar_menu(self):
        print("HOTEL DEL CENTRO HISTORICO DE CUENCA")
        print("-"*50)
        print("------MENU------")
        print("1. Registrar Tipo de Habitacion")
        print("2. Mostrar Tipo Habitacion")
        print("3. Reservar Habitacion")
        print("4. Buscar por nombre ")
        print("5. Mostrar Reserva")
        print("6. Anular Reserva")
        print("7. Reporte general ")
        print("8. Salir")
        return input("Ingrese una opción: ")
    
    def ingresar_tipo_habitacion(self):
        tipo = input("Ingrese el tipo de habitacion: \n 1. Simple \n 2. Doble \n 3. Suite \n")
        precio = float(input("Ingrese el precio de la habitacion por noche: "))
        num_disponibles = int(input("Ingrese el número de habitaciones disponibles: "))
        return tipo, precio, num_disponibles

    def pedir_reserva(self):
        codigo = int(input("Código del tipo de habitación: "))
        cantidad = int(input("Cantidad de habitaciones: "))
        noches = int(input("Número de noches (1 a 15): "))
        return codigo, cantidad, noches
    
    def pedir_busqueda(self):
        return input("Ingrese el nombre a buscar: ")

    def pedir_numero_reserva(self):
        return int(input("Número de reserva a anular: "))

    def mostrar_habitaciones(self, lista_habitaciones):
        if not lista_habitaciones:
            print("\nNo hay tipos de habitación para mostrar.")
            return
        print(f"\n{'Código':<6} | {'Tipo':<16} | {'Precio/Noche':<10} | Disponibles")
        print("-" * 52)
        for h in lista_habitaciones:
            print(h)

    def mostrar_reservas(self, lista_reservas):
        if not lista_reservas:
            print("\nNo hay reservas registradas.")
            return
        print(
            f"\n{'N.º':<4} | {'Código':<6} | {'Habs':<5} | {'Noches':<6} | "
            f"{'Total':<9} | {'Fecha':<16} | Estado"
        )
        print("-" * 74)
        for r in lista_reservas:
            print(r)

    def mostrar_reporte(self, datos):
        print("\n=== REPORTE GENERAL DEL HOTEL ===")
        print(f"Tipos registrados:       {datos['tipos_registrados']}")
        print(f"Habitaciones libres:     {datos['habitaciones_libres']}")
        print(f"Reservas activas:        {datos['reservas_activas']}")
        print(f"Reservas anuladas:       {datos['reservas_anuladas']}")
        print(f"Ingresos totales:        ${datos['ingresos']:,.2f}")
        sin_disp = (
            ", ".join(datos["sin_disponibilidad"])
            if datos["sin_disponibilidad"]
            else "Ninguno"
        )
        print(f"Tipos sin disponibilidad: {sin_disp}")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def mostrar_error(self, error):
        print(f"Error: {error}")