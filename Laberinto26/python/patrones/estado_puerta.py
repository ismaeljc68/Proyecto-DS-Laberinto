class EstadoPuerta:
    def abrir(self, una_puerta):
        pass

    def cerrar(self, una_puerta):
        pass

    def desbloquear(self, una_puerta, pin_intento):
        pass

    def entrar(self, alguien, una_puerta):
        raise NotImplementedError()

    def esta_abierta(self):
        return False

    def esta_cerrada(self):
        return False

    def esta_bloqueada(self):
        return False


from patrones.abierta import Abierta
from patrones.cerrada import Cerrada
