import copy
from entes.ente import Ente
from patrones.prototipo import Prototipo


class Bicho(Ente, Prototipo):
    def __init__(self, modo):
        super().__init__()
        self.modo = modo

    def actua(self):
        self.modo.actua(self)

    def buscar_enemigo(self):
        if self.juego:
            return self.juego.buscar_personaje(self)
        return None

    def es_agresivo(self):
        return self.modo.es_agresivo()

    def es_perezoso(self):
        return self.modo.es_perezoso()

    def muero(self):
        if self.juego:
            self.juego.muere_bicho(self)

    def obtener_orientacion_aleatoria(self):
        if self.posicion:
            return self.posicion.obtener_orientacion_aleatoria()
        return None

    def clonar(self):
        return copy.deepcopy(self)

    def __str__(self):
        return f"Bicho-{self.modo}"
