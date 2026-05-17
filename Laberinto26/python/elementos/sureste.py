from patrones.singleton import SingletonMeta
from elementos.orientacion import Orientacion

class Sureste(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Sureste"
    def caminar(self, un_bicho):
        un_bicho.posicion.forma.se.entrar(un_bicho)
    def obtener_elemento(self, una_forma): return una_forma.se
    def poner_elemento(self, un_em, un_cont): un_cont.se = un_em
    def recorrer(self, un_bloque, un_cont): un_cont.se.recorrer(un_bloque)
    def aceptar(self, visitor, una_forma): una_forma.se.aceptar(visitor)
