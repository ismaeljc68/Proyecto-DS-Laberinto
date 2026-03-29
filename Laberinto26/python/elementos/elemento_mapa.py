class ElementoMapa:
    def entrar(self, alguien):
        raise NotImplementedError("Subclase debe implementar entrar()")
        
    def es_bomba(self):
        return False
        
    def es_puerta(self):
        return False
        
    def recorrer(self, un_bloque):
        raise NotImplementedError("Subclase debe implementar recorrer()")
