from python_src.elementos.contenedor import Laberinto
from python_src.elementos.formas import Cuadrado
from python_src.elementos.orientaciones import Norte, Sur, Este, Oeste
from python_src.juego.juego import Juego
from python_src.creacionales.factorias import FactoriaJuego

class LaberintoBuilder:
    """Patrón Builder."""
    def __init__(self, factoria=None):
        self.laberinto = None
        self.juego = Juego()
        self.factoria = factoria or FactoriaJuego()
        
    def fabricar_laberinto(self):
        self.laberinto = Laberinto()
        self.juego.laberinto = self.laberinto
        
    def fabricar_juego(self):
        pass
        
    def fabricar_forma(self):
        forma = Cuadrado()
        forma.agregar_orientacion(Norte())
        forma.agregar_orientacion(Sur())
        forma.agregar_orientacion(Este())
        forma.agregar_orientacion(Oeste())
        return forma
        
    def fabricar_habitacion(self, un_num):
        hab = self.factoria.fabricar_habitacion(un_num)
        hab.forma = self.fabricar_forma()
        hab.forma.num = un_num
        
        for orien in hab.forma.orientaciones:
            hab.poner_en(orien, self.factoria.fabricar_pared())
            
        self.laberinto.agregar_habitacion(hab)
        return hab
        
    def fabricar_puerta(self, num1, or1, num2, or2):
        lado1 = self.laberinto.obtener_habitacion(num1)
        lado2 = self.laberinto.obtener_habitacion(num2)
        
        pt = self.factoria.fabricar_puerta()
        pt.lado1 = lado1
        pt.lado2 = lado2
        
        lado1.poner_en(or1, pt)
        lado2.poner_en(or2, pt)
        
    def fabricar_bomba_en(self, padre):
        bm = self.factoria.fabricar_bomba()
        padre.agregar_hijo(bm)
        
    def fabricar_bicho_modo(self, modo_str, posicion_num):
        from python_src.entes.bicho import Bicho
        from python_src.entes.modo import Agresivo, Perezoso
        modo = Agresivo() if modo_str.lower() == 'agresivo' else Perezoso()
        
        bicho = Bicho(modo)
        hab = self.juego.laberinto.obtener_habitacion(posicion_num)
        if hab:
            hab.entrar(bicho)
            
        self.juego.agregar_bicho(bicho)

class Director:
    def __init__(self, builder):
        self.builder = builder
        self.dict_config = {}
        
    def procesar(self, config_dict):
        self.dict_config = config_dict
        self.builder.fabricar_laberinto()
        self.builder.fabricar_juego()
        
        for hab_num in self.dict_config.get('habitaciones', []):
            self.builder.fabricar_habitacion(hab_num)
            
        for pt in self.dict_config.get('puertas', []):
            self.builder.fabricar_puerta(pt[0], pt[1], pt[2], pt[3])
            
        for bicho in self.dict_config.get('bichos', []):
            self.builder.fabricar_bicho_modo(bicho['modo'], bicho['posicion'])
