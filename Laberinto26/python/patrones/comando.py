class Comando:
    def __init__(self, receptor=None):
        self.receptor = receptor

    def ejecutar(self, alguien=None):
        raise NotImplementedError()


from patrones.abrir import Abrir
from patrones.cerrar import Cerrar
from patrones.entrar import Entrar
from patrones.coger import Coger
from patrones.usar import Usar
