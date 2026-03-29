from python_src.entes.ente import Ente

class Personaje(Ente):
    def __init__(self, nombre):
        super().__init__()
        self.nombre = nombre
        
    def buscar_enemigo(self):
        # In this simplistic version, character doesn't auto-seek bugs
        return None
        
    def muero(self):
        if self.juego:
            self.juego.muere_personaje()
            
    def __str__(self):
        return f"Personaje({self.nombre})"
