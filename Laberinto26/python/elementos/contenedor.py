from python_src.elementos.elemento_mapa import ElementoMapa
from python_src.elementos.hojas import Pared

class Contenedor(ElementoMapa):
    def __init__(self):
        self.hijos = []
        self.forma = None
        self.num = None

    def agregar_hijo(self, em):
        self.hijos.append(em)

    def eliminar_hijo(self, em):
        if em in self.hijos:
            self.hijos.remove(em)

    def agregar_orientacion(self, una_or):
        if self.forma:
            self.forma.agregar_orientacion(una_or)

    def eliminar_orientacion(self, una_or):
        if self.forma:
            self.forma.eliminar_orientacion(una_or)

    def entrar(self, alguien):
        print(f"{alguien} está en {self.__class__.__name__} {self.num if self.num else ''}")
        alguien.posicion = self
        
    def obtener_orientacion_aleatoria(self):
        if self.forma:
            return self.forma.obtener_orientacion_aleatoria()
        return None

    def ir_al(self, una_or, alguien):
        if self.forma:
            self.forma.ir_al(una_or, alguien)
        else:
            print(f"No hay camino hacia {una_or}.")

    def poner_en(self, una_or, elemento):
        if self.forma:
            self.forma.poner_en(una_or, elemento)

    def recorrer(self, un_bloque):
        print(f"[{self.__class__.__name__} {self.num if self.num else ''}]")
        un_bloque(self)
        for hijo in self.hijos:
            hijo.recorrer(un_bloque)
        
        # Recorrer orientaciones (paredes, puertas)
        if self.forma:
            for orien, elem in self.forma.elementos_por_orientacion.items():
                # Evitar loops infinitos con puertas que referencian a contenedores
                if isinstance(elem, Pared) or getattr(elem, 'es_puerta', lambda: False)():
                    elem.recorrer(un_bloque)


class Habitacion(Contenedor):
    pass

class Armario(Contenedor):
    pass

class Laberinto(Contenedor):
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
