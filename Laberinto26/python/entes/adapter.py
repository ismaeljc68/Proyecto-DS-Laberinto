from python_src.entes.bicho import Bicho

class AlienExistente:
    """Clase legacy/externa que tiene una interfaz incompatible."""
    def __init__(self):
        self.health = 100
        self.damage = 5
        
    def make_move(self):
        print("AlienExterno se mueve erráticamente.")
        
    def slash_attack(self):
        print("AlienExterno hace ataque cortante.")

class BichoAdapter(Bicho):
    """Adapter para integrar AlienExistente al sistema como un Bicho normal."""
    def __init__(self, alien, modo):
        super().__init__(modo)
        self.alien = alien
        self.vidas = alien.health
        self.poder = alien.damage
        
    def actua(self):
        self.alien.make_move()
        super().actua()
        
    def ataca(self):
        self.alien.slash_attack()
        super().atacar()
        
    def __str__(self):
        return "BichoAdapter(Alien)"
