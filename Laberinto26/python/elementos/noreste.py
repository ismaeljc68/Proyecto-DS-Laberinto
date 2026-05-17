from patrones.singleton import SingletonMeta
from elementos.orientacion import Orientacion

class Noreste(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Noreste"
    def caminar(self, un_bicho):
        un_bicho.posicion.forma.ne.entrar(un_bicho)
    def obtener_elemento(self, una_forma): return una_forma.ne
    def poner_elemento(self, un_em, un_cont): un_cont.ne = un_em
    def recorrer(self, un_bloque, un_cont): un_cont.ne.recorrer(un_bloque)
    def aceptar(self, visitor, una_forma): una_forma.ne.aceptar(visitor)
