from elementos.hoja import Hoja

class Decorator(Hoja):
    def __init__(self, em=None):
        super().__init__()
        self.em = em

    def recorrer(self, un_bloque):
        print(f"[{self.__class__.__name__}]")
        if self.em:
            self.em.recorrer(un_bloque)
        un_bloque(self)

    def entrar(self, alguien):
        if self.em:
            self.em.entrar(alguien)

    def aceptar(self, visitor):
        raise NotImplementedError()
