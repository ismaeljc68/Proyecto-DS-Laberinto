from entes.ente import Ente
from entes.inventario import Inventario


class Personaje(Ente):
    def __init__(self, nombre):
        super().__init__()
        self.nombre = nombre
        self.inventario = Inventario()

    def ir_a(self, una_or):
        una_or.caminar(self)

    def buscar_enemigo(self):
        if self.juego:
            return self.juego.buscar_bicho()
        return None

    def muero(self):
        if self.juego:
            self.juego.muere_personaje()

    def __str__(self):
        return self.nombre
