from patrones.visitor import Visitor

class VisitorCerrarPuertas(Visitor):
    def visitar_puerta(self, puerta):
        puerta.cerrar()
