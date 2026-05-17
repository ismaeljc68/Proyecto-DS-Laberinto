from patrones.comando_base import Comando

class Entrar(Comando):
    def ejecutar(self, alguien):
        self.receptor.entrar(alguien)
