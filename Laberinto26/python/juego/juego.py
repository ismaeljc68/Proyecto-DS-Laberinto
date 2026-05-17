import threading
import copy


class Juego:
    def __init__(self):
        self.laberinto = None
        self.bichos = []
        self.person = None
        self.hilos = {}
        self.prototipo = None
        self._fin = threading.Event()

    def agregar_bicho(self, un_bicho):
        self.bichos.append(un_bicho)
        un_bicho.juego = self

    def agregar_personaje(self, nombre_o_personaje):
        from entes.personaje import Personaje
        if isinstance(nombre_o_personaje, str):
            self.person = Personaje(nombre_o_personaje)
        else:
            self.person = nombre_o_personaje
        self.person.juego = self
        if self.laberinto:
            hab1 = self.laberinto.obtener_habitacion(1)
            if hab1:
                hab1.entrar(self.person)

    def clonar(self):
        return copy.deepcopy(self.prototipo)

    def buscar_personaje(self, un_bicho):
        if self.person and un_bicho.posicion == self.person.posicion:
            return self.person
        return None

    def buscar_bicho(self):
        for bicho in self.bichos:
            if bicho.esta_vivo() and bicho.posicion == self.person.posicion:
                return bicho
        return None

    def abrir_puertas(self):
        self.laberinto.recorrer(lambda each: each.abrir() if each.es_puerta() else None)

    def cerrar_puertas(self):
        self.laberinto.recorrer(lambda each: each.cerrar() if each.es_puerta() else None)

    def activar_bombas(self):
        self.laberinto.recorrer(lambda each: each.activar() if each.es_bomba() else None)

    def desactivar_bombas(self):
        self.laberinto.recorrer(lambda each: each.desactivar() if each.es_bomba() else None)

    def todos_muertos(self):
        return not any(b.esta_vivo() for b in self.bichos)

    def numero_habitaciones(self):
        if self.laberinto:
            return self.laberinto.numero_habitaciones()
        return 0

    def obtener_habitacion(self, num):
        if self.laberinto:
            return self.laberinto.obtener_habitacion(num)
        return None

    def lanzar_bicho(self, un_bicho):
        print(f"{un_bicho} se activa")
        def run():
            while un_bicho.esta_vivo():
                un_bicho.actua()
        thread = threading.Thread(target=run, daemon=True)
        self.hilos[un_bicho] = thread
        thread.start()

    def lanzar_todos_los_bichos(self):
        print("Los bichos despiertan")
        for bicho in self.bichos:
            self.lanzar_bicho(bicho)

    def muere_bicho(self, un_bicho):
        self.terminar_bicho(un_bicho)
        if self.todos_muertos():
            print(f"Fin juego. Gana {self.person}")
            self._fin.set()

    def gana_personaje(self):
        print(f"Fin juego. Gana {self.person}")
        self.terminar_todos_los_bichos()
        self._fin.set()

    def muere_personaje(self):
        print("Manmatao. Fin del juego")
        self.terminar_todos_los_bichos()
        self._fin.set()

    def terminar_bicho(self, un_bicho):
        un_bicho.vidas = 0
        print(f"{un_bicho} muere")

    def terminar_todos_los_bichos(self):
        print("Los bichos terminan")
        for bicho in self.bichos:
            self.terminar_bicho(bicho)
