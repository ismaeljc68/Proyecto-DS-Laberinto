from patrones.estado_puerta import EstadoPuerta


class Bloqueada(EstadoPuerta):
    """Estado de puerta que requiere un PIN de 4 digitos para desbloquearse."""

    def __init__(self, pin):
        self._pin = str(pin)

    def abrir(self, una_puerta):
        print(f"Puerta {una_puerta} bloqueada con PIN. Usa desbloquear(pin).")

    def desbloquear(self, una_puerta, pin_intento):
        if str(pin_intento) == self._pin:
            from patrones.abierta import Abierta
            print(f"PIN correcto. Puerta {una_puerta} abierta.")
            una_puerta.estado = Abierta()
        else:
            print(f"PIN incorrecto para puerta {una_puerta}.")

    def entrar(self, alguien, una_puerta):
        print(f"Puerta {una_puerta} bloqueada. {alguien} no puede pasar.")

    def esta_bloqueada(self):
        return True

    def __str__(self):
        return "Bloqueada"
