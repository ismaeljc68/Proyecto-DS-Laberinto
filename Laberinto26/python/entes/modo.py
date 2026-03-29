import time

class Modo:
    # Template Method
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
            un_bicho.posicion.ir_al(orien, un_bicho)
        
    def duerme(self, un_bicho):
        raise NotImplementedError("Implementado por la estrategia concreta")
        
    def es_agresivo(self):
        return False
        
    def es_perezoso(self):
        return False

class Agresivo(Modo):
    def duerme(self, un_bicho):
        print(f"{un_bicho} duerme poco... (1s)")
        time.sleep(1)
        
    def es_agresivo(self):
        return True
        
    def __str__(self):
        return "Agresivo"

class Perezoso(Modo):
    def duerme(self, un_bicho):
        print(f"{un_bicho} duerme profundamente... (3s)")
        time.sleep(3)
        
    def es_perezoso(self):
        return True
        
    def __str__(self):
        return "Perezoso"
