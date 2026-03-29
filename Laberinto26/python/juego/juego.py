import threading
from python_src.patrones.singleton import SingletonMeta

class Juego(metaclass=SingletonMeta):
    """Mediator pattern. Singleton in this context."""
    def __init__(self):
        if hasattr(self, 'inicializado'):
            return
        self.inicializado = True
        
        self.laberinto = None
        self.bichos = []
        self.personaje = None
        self.hilos = {}
        
    def agregar_bicho(self, un_bicho):
        self.bichos.append(un_bicho)
        un_bicho.juego = self

    def agregar_personaje(self, personaje):
        self.personaje = personaje
        personaje.juego = self
        if self.laberinto:
            hab1 = self.laberinto.obtener_habitacion(1)
            if hab1:
                hab1.entrar(personaje)
            
    def buscar_personaje(self, un_bicho):
        # Mediates between Bicho and Personaje
        if self.personaje and un_bicho.posicion == self.personaje.posicion:
            return self.personaje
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
        un_bicho.vidas = 0
        print(f"{un_bicho} muere.")
        if un_bicho in self.bichos:
            self.bichos.remove(un_bicho)
            
    def muere_personaje(self):
        print("El personaje ha muerto. Fin del juego.")
        self.terminar_todos_los_bichos()
        
    def terminar_bicho(self, un_bicho):
        un_bicho.vidas = 0
        
    def terminar_todos_los_bichos(self):
        print("Los bichos terminan su ejecución.")
        for bicho in self.bichos:
            self.terminar_bicho(bicho)
