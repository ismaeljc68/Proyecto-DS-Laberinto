from elementos.elemento_mapa import ElementoMapa


class Contenedor(ElementoMapa):
    def __init__(self):
        super().__init__()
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
        print(f"{alguien} esta en {self}")
        alguien.posicion = self

    def aceptar(self, visitor):
        self.aceptar_contenedor(visitor)
        for hijo in self.hijos:
            hijo.aceptar(visitor)
        if self.forma:
            for orien in self.forma.orientaciones:
                orien.aceptar(visitor, self.forma)

    def aceptar_contenedor(self, visitor):
        raise NotImplementedError()

    def buscar_tunel(self):
        return next((h for h in self.hijos if h.es_tunel()), None)

    def obtener_orientacion_aleatoria(self):
        if self.forma:
            return self.forma.obtener_orientacion_aleatoria()
        return None

    def obtener_orientaciones(self):
        if self.forma:
            return list(self.forma.orientaciones)
        return []

    def poner_en(self, una_or, elemento):
        if self.forma:
            self.forma.poner_en(una_or, elemento)

    def obtener_elemento(self, una_or):
        if self.forma:
            return self.forma.obtener_elemento(una_or)
        return None

    def ir_al(self, una_or, alguien):
        if self.forma:
            elem = self.forma.obtener_elemento(una_or)
            if elem:
                elem.entrar(alguien)

    def recorrer(self, un_bloque):
        print(str(self))
        un_bloque(self)
        for hijo in self.hijos:
            hijo.recorrer(un_bloque)
        if self.forma:
            for orien in self.forma.orientaciones:
                orien.recorrer(un_bloque, self.forma)

    def __str__(self):
        return f"{self.__class__.__name__}-{self.num if self.num else ''}"


from elementos.habitacion import Habitacion
from elementos.armario import Armario
from elementos.laberinto import Laberinto
