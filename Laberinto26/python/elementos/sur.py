from patrones.singleton import SingletonMeta
from elementos.orientacion import Orientacion

class Sur(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Sur"
    def caminar(self, un_bicho):
        un_bicho.posicion.forma.sur.entrar(un_bicho)
    def obtener_elemento(self, una_forma): return una_forma.sur
    def poner_elemento(self, un_em, un_cont): un_cont.sur = un_em
    def recorrer(self, un_bloque, un_cont): un_cont.sur.recorrer(un_bloque)
    def aceptar(self, visitor, una_forma): una_forma.sur.aceptar(visitor)
