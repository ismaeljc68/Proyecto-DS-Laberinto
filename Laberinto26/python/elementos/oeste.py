from patrones.singleton import SingletonMeta
from elementos.orientacion import Orientacion

class Oeste(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Oeste"
    def caminar(self, un_bicho):
        un_bicho.posicion.forma.oeste.entrar(un_bicho)
    def obtener_elemento(self, una_forma): return una_forma.oeste
    def poner_elemento(self, un_em, un_cont): un_cont.oeste = un_em
    def recorrer(self, un_bloque, un_cont): un_cont.oeste.recorrer(un_bloque)
    def aceptar(self, visitor, una_forma): una_forma.oeste.aceptar(visitor)
