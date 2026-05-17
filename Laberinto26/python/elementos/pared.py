from elementos.hoja import Hoja

class Pared(Hoja):
    def entrar(self, alguien):
        print(f"{alguien} se ha chocado con una pared.")

    def aceptar(self, visitor):
        visitor.visitar_pared(self)
