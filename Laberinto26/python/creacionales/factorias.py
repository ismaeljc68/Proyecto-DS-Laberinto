from python_src.elementos.contenedor import Habitacion
from python_src.elementos.hojas import Pared, Puerta
from python_src.elementos.decoradores import Bomba

class ParedBomba(Pared):
    def entrar(self, alguien):
        print(f"¡{alguien} ha tocado una Pared Bomba y explota!")
        alguien.vidas -= 10

class AbstractFactoryJuego:
    """Patrón Abstract Factory."""
    def fabricar_habitacion(self, num):
        raise NotImplementedError()
        
    def fabricar_pared(self):
        raise NotImplementedError()
        
    def fabricar_puerta(self):
        return Puerta()
        
    def fabricar_bomba(self):
        raise NotImplementedError()

class FactoriaJuego(AbstractFactoryJuego):
    """Fábrica estándar para el juego."""
    def fabricar_habitacion(self, num):
        hab = Habitacion()
        hab.num = num
        return hab
        
    def fabricar_pared(self):
        return Pared()
        
    def fabricar_bomba(self):
        return Bomba(Pared())

class FactoriaJuegoBombas(AbstractFactoryJuego):
    """Fábrica para el juego donde las paredes son bombas."""
    def fabricar_habitacion(self, num):
        hab = Habitacion()
        hab.num = num
        return hab
        
    def fabricar_pared(self):
        return ParedBomba()
        
    def fabricar_bomba(self):
        return Bomba(ParedBomba())
