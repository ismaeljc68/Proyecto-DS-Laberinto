import json

from creacionales.laberinto_builder import LaberintoBuilder
from creacionales.laberinto_builder_rombo import LaberintoBuilderRombo


class Director:
    def __init__(self):
        self.builder = None
        self.dict_config = {}

    @property
    def dict(self):
        return self.dict_config

    def leer_archivo(self, ruta):
        with open(ruta, 'r', encoding='utf-8-sig') as f:
            self.dict_config = json.load(f)

    def ini_builder(self):
        forma = self.dict_config.get('forma', 'poligono4')
        if forma == 'rombo':
            self.builder = LaberintoBuilderRombo()
        else:
            self.builder = LaberintoBuilder()

    def fabricar_laberinto(self):
        self.builder.fabricar_laberinto()
        for item in self.dict_config.get('laberinto', []):
            self.fabricar_laberinto_recursivo(item, 'root')
        for puerta in self.dict_config.get('puertas', []):
            if len(puerta) > 4:
                self.builder.fabricar_puerta_bloqueada(
                    puerta[0], puerta[1], puerta[2], puerta[3], puerta[4])
            else:
                self.builder.fabricar_puerta_lado1(
                    puerta[0], puerta[1], puerta[2], puerta[3])

    def fabricar_laberinto_recursivo(self, un_dic, padre):
        con = None
        tipo = un_dic.get('tipo')
        if tipo == 'habitacion':
            con = self.builder.fabricar_habitacion(un_dic.get('num'))
        elif tipo == 'armario':
            con = self.builder.fabricar_armario(un_dic.get('num'), padre)
        elif tipo == 'bomba':
            self.builder.fabricar_bomba_en(padre)
        elif tipo == 'tunel':
            self.builder.fabricar_tunel_en(padre)
        elif tipo == 'trampa':
            self.builder.fabricar_trampa_en(padre)
        elif tipo == 'botiquin':
            self.builder.fabricar_botiquin_en(padre)
        elif tipo == 'zona_radiactiva':
            self.builder.fabricar_zona_radiactiva_en(padre)
        elif tipo == 'objeto_juego':
            nombre = un_dic.get('nombre', 'ObjetoJuego')
            victoria = un_dic.get('victoria', False)
            self.builder.fabricar_objeto_juego_en(padre, nombre, victoria)
        elif tipo == 'spawn':
            modo_str = un_dic.get('modo', 'Agresivo')
            vidas = un_dic.get('vidas', 50)
            self.builder.fabricar_spawn_en(padre, modo_str, vidas)
        for hijo in un_dic.get('hijos', []):
            self.fabricar_laberinto_recursivo(hijo, con)

    def fabricar_juego(self):
        self.builder.fabricar_juego()

    def fabricar_bichos(self):
        for bicho_dict in self.dict_config.get('bichos', []):
            self.builder.fabricar_bicho_modo(bicho_dict['modo'], bicho_dict['posicion'])

    def procesar(self, archivo):
        self.leer_archivo(archivo)
        self.ini_builder()
        self.fabricar_laberinto()
        self.fabricar_juego()
        self.fabricar_bichos()

    def obtener_juego(self):
        return self.builder.juego
