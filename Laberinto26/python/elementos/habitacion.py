from elementos.contenedor import Contenedor


class Habitacion(Contenedor):
    def aceptar_contenedor(self, visitor):
        visitor.visitar_habitacion(self)

    def entrar(self, alguien):
        super().entrar(alguien)
        for hijo in self.hijos:
            if hijo.es_zona_radiactiva() or hijo.es_spawn() or hijo.es_trampa() or hijo.es_botiquin():
                hijo.entrar(alguien)

    def __str__(self):
        return f"Hab-{self.num}"
