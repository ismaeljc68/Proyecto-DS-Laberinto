from elementos.hoja import Hoja


class ObjetoJuego(Hoja):
    """Hoja recogible que el Personaje puede guardar en su Inventario y usar."""

    def __init__(self, nombre="ObjetoJuego"):
        super().__init__()
        self.nombre = nombre
        self.cura = 15
        self.es_victoria = False

    def entrar(self, alguien):
        print(f"{alguien} ve {self} en la habitacion.")

    def usar(self, alguien):
        alguien.vidas += self.cura
        print(f"{alguien} usa {self}. Vidas: {alguien.vidas}")

    def es_objeto_juego(self):
        return True

    def aceptar(self, visitor):
        visitor.visitar_objeto_juego(self)

    def __str__(self):
        return self.nombre
