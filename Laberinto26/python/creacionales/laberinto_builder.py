from elementos.contenedor import Laberinto, Habitacion, Armario
from elementos.hojas import Pared, Puerta, Tunel, Trampa, Botiquin, ObjetoJuego, Spawn
from elementos.decoradores import Bomba, ZonaRadiactiva
from elementos.formas import Cuadrado, Rombo
from elementos.orientaciones import Norte, Sur, Este, Oeste, Noreste, Noroeste, Sureste, Suroeste
from juego.juego import Juego
from entes.bicho import Bicho
from entes.modo import Agresivo, Perezoso, Patrullero
from patrones.comando import Abrir, Coger


class LaberintoBuilder:
    def __init__(self):
        self.laberinto = None
        self.juego = None

    def asignar_orientaciones(self, una_forma):
        una_forma.orientaciones.append(self.fabricar_norte())
        una_forma.orientaciones.append(self.fabricar_este())
        una_forma.orientaciones.append(self.fabricar_sur())
        una_forma.orientaciones.append(self.fabricar_oeste())

    def fabricar_laberinto(self):
        self.laberinto = Laberinto()

    def fabricar_juego(self):
        self.juego = Juego()
        self.juego.prototipo = self.laberinto
        self.juego.laberinto = self.juego.clonar()

    def fabricar_forma(self):
        forma = Cuadrado()
        self.asignar_orientaciones(forma)
        return forma

    def fabricar_habitacion(self, un_num):
        hab = Habitacion()
        hab.num = un_num
        hab.forma = self.fabricar_forma()
        hab.forma.num = un_num
        for orien in hab.forma.orientaciones:
            hab.poner_en(orien, self.fabricar_pared())
        self.laberinto.agregar_habitacion(hab)
        return hab

    def fabricar_armario(self, un_num, un_cont):
        arm = Armario()
        arm.num = un_num
        arm.forma = self.fabricar_forma()
        arm.forma.num = un_num
        for orien in arm.forma.orientaciones:
            arm.poner_en(orien, self.fabricar_pared())
        pt = Puerta()
        pt.lado1 = arm
        pt.lado2 = un_cont
        arm.poner_en(self.fabricar_este(), pt)
        un_cont.agregar_hijo(arm)
        return arm

    def fabricar_bomba_en(self, padre):
        padre.agregar_hijo(Bomba())

    def fabricar_tunel_en(self, padre):
        padre.agregar_hijo(Tunel())

    def fabricar_trampa_en(self, padre):
        padre.agregar_hijo(Trampa())

    def fabricar_botiquin_en(self, padre):
        padre.agregar_hijo(Botiquin())

    def fabricar_zona_radiactiva_en(self, padre):
        padre.agregar_hijo(ZonaRadiactiva())

    def fabricar_spawn_en(self, padre, modo_str='Agresivo', vidas=50):
        modos = {'Agresivo': Agresivo, 'Perezoso': Perezoso, 'Patrullero': Patrullero}
        modo_cls = modos.get(modo_str, Agresivo)
        molde = Bicho(modo_cls())
        molde.vidas = vidas
        sp = Spawn(molde)
        padre.agregar_hijo(sp)
        return sp

    def fabricar_objeto_juego_en(self, padre, nombre="ObjetoJuego", victoria=False):
        obj = ObjetoJuego(nombre)
        obj.es_victoria = victoria
        obj.agregar_comando(Coger(obj))
        padre.agregar_hijo(obj)

    def fabricar_puerta_lado1(self, num1, una_or_str, num2, otra_or_str):
        lado1 = self.laberinto.obtener_habitacion(num1)
        lado2 = self.laberinto.obtener_habitacion(num2)
        pt = Puerta()
        pt.lado1 = lado1
        pt.lado2 = lado2
        obj_or1 = getattr(self, f'fabricar_{una_or_str.lower()}')()
        obj_or2 = getattr(self, f'fabricar_{otra_or_str.lower()}')()
        pt.agregar_comando(Abrir(pt))
        lado1.poner_en(obj_or1, pt)
        lado2.poner_en(obj_or2, pt)

    def fabricar_puerta_bloqueada(self, num1, una_or_str, num2, otra_or_str, pin):
        from patrones.bloqueada import Bloqueada
        lado1 = self.laberinto.obtener_habitacion(num1)
        lado2 = self.laberinto.obtener_habitacion(num2)
        pt = Puerta()
        pt.estado = Bloqueada(pin)
        pt.lado1 = lado1
        pt.lado2 = lado2
        obj_or1 = getattr(self, f'fabricar_{una_or_str.lower()}')()
        obj_or2 = getattr(self, f'fabricar_{otra_or_str.lower()}')()
        lado1.poner_en(obj_or1, pt)
        lado2.poner_en(obj_or2, pt)

    def fabricar_bicho_modo(self, modo_str, posicion_num):
        modo = getattr(self, f'fabricar_{modo_str.lower()}')()
        hab = self.juego.laberinto.obtener_habitacion(posicion_num)
        bicho = Bicho(modo)
        if hab:
            hab.entrar(bicho)
        self.juego.agregar_bicho(bicho)
        bicho.juego = self.juego

    def fabricar_agresivo(self): return Agresivo()
    def fabricar_perezoso(self): return Perezoso()
    def fabricar_patrullero(self): return Patrullero()
    def fabricar_norte(self): return Norte()
    def fabricar_sur(self): return Sur()
    def fabricar_este(self): return Este()
    def fabricar_oeste(self): return Oeste()
    def fabricar_noreste(self): return Noreste()
    def fabricar_noroeste(self): return Noroeste()
    def fabricar_sureste(self): return Sureste()
    def fabricar_suroeste(self): return Suroeste()
    def fabricar_pared(self): return Pared()
