import time


class Modo:
    def actua(self, un_bicho):
        self.camina(un_bicho)
        self.ataca(un_bicho)
        self.duerme(un_bicho)

    def ataca(self, un_bicho):
        un_bicho.atacar()

    def camina(self, un_bicho):
        orien = un_bicho.obtener_orientacion_aleatoria()
        if un_bicho.posicion and orien:
            print(f"{un_bicho} intenta caminar hacia {orien}")
            orien.caminar(un_bicho)

    def duerme(self, un_bicho):
        raise NotImplementedError()

    def es_agresivo(self):
        return False

    def es_perezoso(self):
        return False

    def es_patrullero(self):
        return False


from entes.agresivo import Agresivo
from entes.perezoso import Perezoso
from entes.patrullero import Patrullero
