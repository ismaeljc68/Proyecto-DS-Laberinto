from elementos.forma import Forma

class Rombo(Forma):
    def __init__(self):
        super().__init__()
        self.ne = None
        self.no = None
        self.se = None
        self.so = None

    def __str__(self):
        return "Rombo"
