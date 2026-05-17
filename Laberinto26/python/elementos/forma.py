import random

class Forma:
    def __init__(self):
        self.orientaciones = []
        self.num = None

    def agregar_orientacion(self, una_or):
        self.orientaciones.append(una_or)

    def eliminar_orientacion(self, una_or):
        if una_or in self.orientaciones:
            self.orientaciones.remove(una_or)

    def obtener_orientacion_aleatoria(self):
        if not self.orientaciones:
            return None
        return random.choice(self.orientaciones)

    def poner_en(self, una_or, elemento):
        una_or.poner_elemento(elemento, self)

    def obtener_elemento(self, una_or):
        return una_or.obtener_elemento(self)
