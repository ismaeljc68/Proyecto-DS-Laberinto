import time
from entes.modo import Modo

class Patrullero(Modo):
    """Recorre las orientaciones en orden ciclico (N->E->S->O->N...) en lugar de aleatoriamente."""

    def __init__(self):
        self._indice = 0

    def camina(self, un_bicho):
        if not un_bicho.posicion:
            return
        orientaciones = un_bicho.posicion.obtener_orientaciones()
        if not orientaciones:
            return
        orien = orientaciones[self._indice % len(orientaciones)]
        self._indice += 1
        print(f"{un_bicho} patrulla hacia {orien}")
        orien.caminar(un_bicho)

    def duerme(self, un_bicho):
        print(f"{un_bicho} patrulla... (2s)")
        time.sleep(2)

    def es_patrullero(self):
        return True

    def __str__(self):
        return "Patrullero"
