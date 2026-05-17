from elementos.hoja import Hoja

class Botiquin(Hoja):
    """Elemento hoja que restaura vidas al Personaje cuando entra en su habitacion."""

    def __init__(self):
        super().__init__()
        self.cura = 20

    def entrar(self, alguien):
        alguien.vidas += self.cura
        print(f"{alguien} usa el botiquin. Vidas: {alguien.vidas}")

    def es_botiquin(self):
        return True

    def aceptar(self, visitor):
        visitor.visitar_botiquin(self)

    def __str__(self):
        return "Botiquin"
