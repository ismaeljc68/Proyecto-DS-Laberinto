import time
from entes.modo import Modo

class Agresivo(Modo):
    def duerme(self, un_bicho):
        print(f"{un_bicho} duerme poco... (1s)")
        time.sleep(1)

    def es_agresivo(self):
        return True

    def __str__(self):
        return "Agresivo"
