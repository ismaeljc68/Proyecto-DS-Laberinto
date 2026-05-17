import copy
from elementos.hoja import Hoja


class Spawn(Hoja):
    def __init__(self, molde=None):
        super().__init__()
        self.molde = molde
        self.bichos_generados = []

    def generar(self):
        if self.molde is None:
            return None
        nuevo = self.molde.clonar()
        self.bichos_generados.append(nuevo)
        return nuevo

    def entrar(self, alguien):
        from entes.personaje import Personaje
        if not isinstance(alguien, Personaje):
            return
        nuevo_bicho = self.generar()
        if nuevo_bicho and alguien.juego:
            nuevo_bicho.posicion = alguien.posicion
            alguien.juego.agregar_bicho(nuevo_bicho)
            alguien.juego.lanzar_bicho(nuevo_bicho)
            print(f"Spawn genera {nuevo_bicho} en {alguien.posicion}")

    def es_spawn(self): return True

    def aceptar(self, visitor): visitor.visitar_spawn(self)

    def __str__(self): return "Spawn"
