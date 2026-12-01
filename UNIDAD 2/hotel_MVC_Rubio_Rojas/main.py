from modeloHotel import Hotel
from vistaHotel import VistaHotel
from controladorHotel import ControladorHotel

modelo = Hotel()
vista = VistaHotel()
controlador = ControladorHotel(modelo, vista)

controlador.iniciar()