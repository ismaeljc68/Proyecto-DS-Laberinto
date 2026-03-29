import random

class Forma:
    def __init__(self):
        self.orientaciones = []
        self.num = None
        self.elementos_por_orientacion = {}
        
    def agregar_orientacion(self, una_or):
        self.orientaciones.append(una_or)
        
    def eliminar_orientacion(self, una_or):
        if una_or in self.orientaciones:
            self.orientaciones.remove(una_or)
            
    def obtener_orientacion_aleatoria(self):
        if not self.orientaciones:
            return None
        return random.choice(self.orientaciones)
        
    def poner_en(self, una_or, elemento):
        # We store the element directly associated to an orientation instance
        self.elementos_por_orientacion[una_or] = elemento

    def ir_al(self, una_or, alguien):
        elemento = self.elementos_por_orientacion.get(una_or)
        if elemento:
            elemento.entrar(alguien)
        else:
            print(f"No hay nada en dirección {una_or}.")

class Cuadrado(Forma):
    def __str__(self): return "Forma Cuadrado"

class Rombo(Forma):
    def __str__(self): return "Forma Rombo"
