import threading
from elementos.decorator import Decorator


class ZonaRadiactiva(Decorator):
    def __init__(self, em=None):
        super().__init__(em)
        self.poder = 5
        self._timer = None

    def entrar(self, alguien):
        from entes.personaje import Personaje
        print(f"{alguien} sufre radiacion! (-{self.poder} vidas)")
        alguien.es_atacado_por(self)
        if isinstance(alguien, Personaje):
            self._iniciar_tick(alguien)
        if self.em:
            self.em.entrar(alguien)

    def _iniciar_tick(self, alguien):
        self._cancelar_tick()
        self._timer = threading.Timer(2.0, self._tick, args=[alguien])
        self._timer.daemon = True
        self._timer.start()

    def _tick(self, alguien):
        hab = alguien.posicion
        if hab and self in getattr(hab, 'hijos', []) and alguien.esta_vivo():
            print(f"{alguien} sufre radiacion continua! (-{self.poder} vidas)")
            alguien.es_atacado_por(self)
            self._iniciar_tick(alguien)

    def _cancelar_tick(self):
        if self._timer:
            self._timer.cancel()
            self._timer = None

    def es_zona_radiactiva(self): return True
    def aceptar(self, visitor): visitor.visitar_zona_radiactiva(self)
    def __str__(self): return "ZonaRadiactiva"
