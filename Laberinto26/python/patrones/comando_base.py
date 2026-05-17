class Comando:
    def __init__(self, receptor=None):
        self.receptor = receptor

    def ejecutar(self, alguien=None):
        raise NotImplementedError()
