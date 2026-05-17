from patrones.singleton import SingletonMeta
from elementos.orientacion import Orientacion

class Noroeste(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Noroeste"
    def caminar(self, un_bicho):
        un_bicho.posicion.forma.no.entrar(un_bicho)
    def obtener_elemento(self, una_forma): return una_forma.no
    def poner_elemento(self, un_em, un_cont): un_cont.no = un_em
    def recorrer(self, un_bloque, un_cont): un_cont.no.recorrer(un_bloque)
    def aceptar(self, visitor, una_forma): una_forma.no.aceptar(visitor)
