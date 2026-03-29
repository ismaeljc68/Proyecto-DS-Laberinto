from python_src.elementos.contenedor import Habitacion

class HabitacionProxy(Habitacion):
    """
    Proxy Pattern: Controls access to a Habitacion, enabling lazy loading 
    or conditional access based on the entity entering it.
    """
    def __init__(self, num, requiere_llave=False):
        super().__init__()
        self.num = num
        self.requiere_llave = requiere_llave
        self.habitacion_real = None

    def cargar_real(self):
        if not self.habitacion_real:
            # Lazy loading mechanism could invoke AbstractFactory here
            print(f"[Proxy] Cargando instancia real de la Habitación {self.num}...")
            from python_src.creacionales.factorias import FactoriaJuego
            fact = FactoriaJuego()
            self.habitacion_real = fact.fabricar_habitacion(self.num)
            
    def entrar(self, alguien):
        if self.requiere_llave and not getattr(alguien, 'tiene_llave', False):
            print(f"[Proxy] Acceso denegado: La habitación {self.num} está bloqueada. {alguien} necesita una llave.")
            return
            
        self.cargar_real()
        self.habitacion_real.entrar(alguien)

    def recorrer(self, un_bloque):
        if self.habitacion_real:
            self.habitacion_real.recorrer(un_bloque)
        else:
            print(f"[Proxy de Habitacion {self.num} (no cargada)]")
