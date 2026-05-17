from creacionales.laberinto_builder import LaberintoBuilder
from elementos.formas import Rombo
from elementos.orientaciones import Noreste, Noroeste, Sureste, Suroeste


class LaberintoBuilderRombo(LaberintoBuilder):
    def asignar_orientaciones(self, una_forma):
        una_forma.orientaciones.append(self.fabricar_noreste())
        una_forma.orientaciones.append(self.fabricar_noroeste())
        una_forma.orientaciones.append(self.fabricar_sureste())
        una_forma.orientaciones.append(self.fabricar_suroeste())

    def fabricar_forma(self):
        forma = Rombo()
        self.asignar_orientaciones(forma)
        return forma
