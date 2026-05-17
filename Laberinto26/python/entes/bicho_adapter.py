from entes.bicho import Bicho
from entes.alien_existente import AlienExistente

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
