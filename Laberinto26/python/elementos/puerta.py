from elementos.hoja import Hoja


class Puerta(Hoja):
    def __init__(self):
        super().__init__()
        from patrones.estado_puerta import Cerrada
        self.estado = Cerrada()
        self.lado1 = None
        self.lado2 = None

    def abrir(self):
        self.estado.abrir(self)

    def cerrar(self):
        self.estado.cerrar(self)

    def desbloquear(self, pin):
        self.estado.desbloquear(self, pin)

    def entrar(self, alguien):
        self.estado.entrar(alguien, self)

    def puede_entrar(self, alguien):
        if alguien.posicion == self.lado1:
            self.lado2.entrar(alguien)
        else:
            self.lado1.entrar(alguien)

    def esta_abierta(self):
        return self.estado.esta_abierta()

    def esta_cerrada(self):
        return self.estado.esta_cerrada()

    def esta_bloqueada(self):
        return self.estado.esta_bloqueada()

    def es_puerta(self):
        return True

    def aceptar(self, visitor):
        visitor.visitar_puerta(self)

    def __str__(self):
        n1 = getattr(self.lado1, 'num', '?')
        n2 = getattr(self.lado2, 'num', '?')
        return f"Puerta-{n1}-{n2}"
