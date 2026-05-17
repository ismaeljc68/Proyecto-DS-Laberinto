from elementos.contenedor import Contenedor


class Laberinto(Contenedor):
    def aceptar_contenedor(self, visitor):
        pass

    def aceptar(self, visitor):
        for hijo in self.hijos:
            hijo.aceptar(visitor)

    def entrar(self, alguien):
        print(f"{alguien} ha entrado en el laberinto.")
        hab1 = self.obtener_habitacion(1)
        if hab1:
            hab1.entrar(alguien)

    def agregar_habitacion(self, una_hab):
        self.agregar_hijo(una_hab)

    def obtener_habitacion(self, un_num):
        for hijo in self.hijos:
            if getattr(hijo, 'num', None) == un_num:
                return hijo
        return None

    def numero_habitaciones(self):
        return len(self.hijos)

    def recorrer(self, un_bloque):
        print("Recorriendo el laberinto")
        for hijo in self.hijos:
            hijo.recorrer(un_bloque)

    def __str__(self):
        return "Laberinto"
