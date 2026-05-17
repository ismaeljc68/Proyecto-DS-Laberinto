from patrones.estado_puerta import EstadoPuerta

class Abierta(EstadoPuerta):
    def cerrar(self, una_puerta):
        from patrones.cerrada import Cerrada
        print(f"Cerramos {una_puerta}")
        una_puerta.estado = Cerrada()

    def entrar(self, alguien, una_puerta):
        una_puerta.puede_entrar(alguien)

    def esta_abierta(self):
        return True
