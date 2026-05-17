class Inventario:
    """Contenedor de ObjetoJuego para el Personaje, con capacidad maxima."""

    def __init__(self, capacidad_maxima=5):
        self.capacidadMaxima = capacidad_maxima
        self.objetos = []

    def añadir(self, objeto_juego):
        if len(self.objetos) >= self.capacidadMaxima:
            print(f"Inventario lleno (max {self.capacidadMaxima}).")
            return False
        self.objetos.append(objeto_juego)
        print(f"{objeto_juego} añadido al inventario.")
        return True

    def quitar(self, objeto_juego):
        if objeto_juego in self.objetos:
            self.objetos.remove(objeto_juego)
            return True
        return False

    def esta_lleno(self):
        return len(self.objetos) >= self.capacidadMaxima

    def esta_vacio(self):
        return len(self.objetos) == 0

    def __len__(self):
        return len(self.objetos)

    def __str__(self):
        if self.esta_vacio():
            return "Inventario vacio"
        return f"Inventario: {', '.join(str(o) for o in self.objetos)}"
