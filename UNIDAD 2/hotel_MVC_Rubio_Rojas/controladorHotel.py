class ControladorHotel:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista
    def iniciar(self):
        while True:
            op = self.vista.mostrar_menu()

            if op == "1":
                try:
                    tipo, precio, disponibles = self.vista.pedir_tipo_habitacion()
                    nuevo = self.modelo.registrar(tipo, precio, disponibles)
                    self.vista.mostrar_mensaje(
                        f"Tipo '{nuevo.tipo}' registrado con el código {nuevo.codigo}."
                    )
                except ValueError as e:
                    self.vista.mostrar_error(e)

            elif op == "2":
                self.vista.mostrar_habitaciones(self.modelo.habitaciones)

            elif op == "3":
                try:
                    codigo, cantidad, noches = self.vista.pedir_reserva()
                    reserva, tipo_hab = self.modelo.reservar(codigo, cantidad, noches)
                    self.vista.mostrar_mensaje(
                        f"Reserva N.º {reserva.numero} registrada. "
                        f"Total: ${reserva.total:.2f}. "
                        f"Quedan {tipo_hab.disponibles} habitaciones."
                    )
                except ValueError as e:
                    self.vista.mostrar_error(e)

            elif op == "4":
                try:
                    texto = self.vista.pedir_busqueda()
                    encontrados = self.modelo.buscar(texto)
                    self.vista.mostrar_habitaciones(encontrados)
                except ValueError as e:
                    self.vista.mostrar_error(e)

            elif op == "5":
                try:
                    num = self.vista.pedir_numero_reserva()
                    reserva, tipo_hab = self.modelo.anular(num)
                    self.vista.mostrar_mensaje(
                        f"Reserva N.º {reserva.numero} anulada. "
                        f"Vuelven {reserva.habitaciones} habitaciones al código {tipo_hab.codigo} "
                        f"(disponibles: {tipo_hab.disponibles})."
                    )
                except ValueError as e:
                    self.vista.mostrar_error(e)

            elif op == "6":
                self.vista.mostrar_reservas(self.modelo.reservas)

            elif op == "7":
                datos = self.modelo.reporte()
                self.vista.mostrar_reporte(datos)

            elif op == "8":
                self.modelo.guardar()
                self.vista.mostrar_mensaje("Archivos guardados. Saliendo del sistema...")
                break

            else:
                self.vista.mostrar_error("Opción no válida. Elija del 1 al 8.")