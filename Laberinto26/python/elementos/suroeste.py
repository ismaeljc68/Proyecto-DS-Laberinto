from patrones.singleton import SingletonMeta
from elementos.orientacion import Orientacion

class Suroeste(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Suroeste"
    def caminar(self, un_bicho):
        un_bicho.posicion.forma.so.entrar(un_bicho)
    def obtener_elemento(self, una_forma): return una_forma.so
    def poner_elemento(self, un_em, un_cont): un_cont.so = un_em
    def recorrer(self, un_bloque, un_cont): un_cont.so.recorrer(un_bloque)
    def aceptar(self, visitor, una_forma): una_forma.so.aceptar(visitor)
