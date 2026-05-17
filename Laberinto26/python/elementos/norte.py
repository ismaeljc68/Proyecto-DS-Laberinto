from patrones.singleton import SingletonMeta
from elementos.orientacion import Orientacion

class Norte(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Norte"
    def caminar(self, un_bicho):
        un_bicho.posicion.forma.norte.entrar(un_bicho)
    def obtener_elemento(self, una_forma): return una_forma.norte
    def poner_elemento(self, un_em, un_cont): un_cont.norte = un_em
    def recorrer(self, un_bloque, un_cont): un_cont.norte.recorrer(un_bloque)
    def aceptar(self, visitor, una_forma): una_forma.norte.aceptar(visitor)
