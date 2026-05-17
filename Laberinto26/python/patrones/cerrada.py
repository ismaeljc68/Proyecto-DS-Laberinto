from patrones.estado_puerta import EstadoPuerta

class Cerrada(EstadoPuerta):
    def abrir(self, una_puerta):
        from patrones.abierta import Abierta
        print(f"Abrimos {una_puerta}")
        una_puerta.estado = Abierta()

    def entrar(self, alguien, una_puerta):
        print(f"Puerta {una_puerta} cerrada")

    def esta_cerrada(self):
        return True
