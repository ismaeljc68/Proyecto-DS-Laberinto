class Ente:
    def __init__(self):
        self.poder = 1
        self.vidas = 50
        self.posicion = None
        self.juego = None # Reference to Mediator (Juego)
        
    def atacar(self):
        enemigo = self.buscar_enemigo()
        if enemigo:
            enemigo.es_atacado_por(self)
            
    def buscar_enemigo(self):
        raise NotImplementedError()
        
    def es_atacado_por(self, alguien):
        self.vidas -= alguien.poder
        print(f"{self} es atacado por {alguien}. Vidas restantes: {self.vidas}")
        if self.vidas <= 0:
            self.muero()
            
    def esta_vivo(self):
        return self.vidas > 0
        
    def muero(self):
        raise NotImplementedError()
