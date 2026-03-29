from python_src.elementos.elemento_mapa import ElementoMapa

class Hoja(ElementoMapa):
    def recorrer(self, un_bloque):
        print(f"[Hoja: {self.__class__.__name__}]")
        un_bloque(self)

class Pared(Hoja):
    def entrar(self, alguien):
        print(f"{alguien} chocó contra una pared.")

class Puerta(Hoja):
    def __init__(self):
        self.abierta = False
        self.lado1 = None
        self.lado2 = None
        
    def entrar(self, alguien):
        if self.abierta:
            otros_lado = self.lado1 if alguien.posicion != self.lado1 else self.lado2
            print(f"{alguien} cruza la puerta hacia su destino.")
            otros_lado.entrar(alguien)
        else:
            print(f"La puerta está cerrada. {alguien} no puede pasar.")

    def abrir(self):
        self.abierta = True
        
    def cerrar(self):
        self.abierta = False
        
    def es_puerta(self):
        return True
