from elementos.decorator import Decorator

class Bomba(Decorator):
    def __init__(self, em=None):
        super().__init__(em)
        self.activa = False

    def activar(self):
        print("Bomba activada")
        self.activa = True

    def desactivar(self):
        print("Bomba desactivada")
        self.activa = False

    def es_bomba(self):
        return True

    def aceptar(self, visitor):
        visitor.visitar_bomba(self)

    def entrar(self, alguien):
        if self.activa:
            print(f"{alguien}, te ha explotado una bomba")
        elif self.em:
            self.em.entrar(alguien)
