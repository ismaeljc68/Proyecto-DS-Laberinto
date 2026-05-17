from elementos.hoja import Hoja

class Trampa(Hoja):
    """Elemento hoja que daña al Personaje cuando entra en su habitacion."""

    def __init__(self):
        super().__init__()
        self.poder = 10

    def entrar(self, alguien):
        print(f"{alguien} ha caido en una trampa!")
        alguien.es_atacado_por(self)

    def es_trampa(self):
        return True

    def aceptar(self, visitor):
        visitor.visitar_trampa(self)

    def __str__(self):
        return "Trampa"
