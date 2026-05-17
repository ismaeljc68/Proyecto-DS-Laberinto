from patrones.comando_base import Comando

class Cerrar(Comando):
    def ejecutar(self, alguien=None):
        self.receptor.cerrar()
