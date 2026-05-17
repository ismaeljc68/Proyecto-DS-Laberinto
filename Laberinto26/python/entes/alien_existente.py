class AlienExistente:
    """Clase legacy/externa que tiene una interfaz incompatible."""
    def __init__(self):
        self.health = 100
        self.damage = 5

    def make_move(self):
        print("AlienExterno se mueve erraticamente.")

    def slash_attack(self):
        print("AlienExterno hace ataque cortante.")
