class Orientacion:
    def caminar(self, un_bicho):
        raise NotImplementedError()

    def obtener_elemento(self, una_forma):
        raise NotImplementedError()

    def poner_elemento(self, un_em, un_cont):
        raise NotImplementedError()

    def recorrer(self, un_bloque, un_cont):
        raise NotImplementedError()

    def aceptar(self, visitor, una_forma):
        raise NotImplementedError()
