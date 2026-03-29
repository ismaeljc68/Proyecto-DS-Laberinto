from python_src.elementos.hojas import Hoja

class Decorator(Hoja):
    def __init__(self, em):
        self.em = em
        
    def recorrer(self, un_bloque):
        print(f"[Decorator: {self.__class__.__name__}]")
        self.em.recorrer(un_bloque)
        un_bloque(self)
        
    def entrar(self, alguien):
        self.em.entrar(alguien)

class Bomba(Decorator):
    def __init__(self, em):
        super().__init__(em)
        self.activa = False
        
    def activar(self):
        self.activa = True
        
    def desactivar(self):
        self.activa = False

    def es_bomba(self):
        return True
        
    def entrar(self, alguien):
        if self.activa:
            print(f"¡BOOM! Una bomba explotó al entrar.")
            alguien.vidas -= 10
        super().entrar(alguien)
