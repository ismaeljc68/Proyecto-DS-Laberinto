import time
from entes.modo import Modo

class Perezoso(Modo):
    def duerme(self, un_bicho):
        print(f"{un_bicho} duerme profundamente... (3s)")
        time.sleep(3)

    def es_perezoso(self):
        return True

    def __str__(self):
        return "Perezoso"
