from patrones.singleton import SingletonMeta
from elementos.orientacion import Orientacion

class Este(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Este"
    def caminar(self, un_bicho):
        un_bicho.posicion.forma.este.entrar(un_bicho)
    def obtener_elemento(self, una_forma): return una_forma.este
    def poner_elemento(self, un_em, un_cont): un_cont.este = un_em
    def recorrer(self, un_bloque, un_cont): un_cont.este.recorrer(un_bloque)
    def aceptar(self, visitor, una_forma): una_forma.este.aceptar(visitor)
