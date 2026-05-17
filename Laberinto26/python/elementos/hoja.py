from elementos.elemento_mapa import ElementoMapa

class Hoja(ElementoMapa):
    def __init__(self):
        super().__init__()

    def recorrer(self, un_bloque):
        print(f"[{self.__class__.__name__}]")
        un_bloque(self)

    def aceptar(self, visitor):
        raise NotImplementedError()
