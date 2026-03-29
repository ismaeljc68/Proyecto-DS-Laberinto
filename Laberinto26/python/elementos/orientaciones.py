from python_src.patrones.singleton import SingletonMeta

class Orientacion:
    def caminar(self, un_bicho):
        raise NotImplementedError()

    def poner_elemento(self, un_em, un_cont):
        raise NotImplementedError()

    def recorrer(self, un_bloque, un_cont):
        raise NotImplementedError()

class Norte(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Norte"
class Sur(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Sur"
class Este(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Este"
class Oeste(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Oeste"
class Noreste(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Noreste"
class Noroeste(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Noroeste"
class Sureste(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Sureste"
class Suroeste(Orientacion, metaclass=SingletonMeta):
    def __str__(self): return "Suroeste"
