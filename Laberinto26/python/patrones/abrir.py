from patrones.comando_base import Comando

class Abrir(Comando):
    def ejecutar(self, alguien=None):
        self.receptor.abrir()
