class ElementoMapa:
    def __init__(self):
        self.comandos = []

    def agregar_comando(self, comando):
        self.comandos.append(comando)

    def eliminar_comando(self, comando):
        if comando in self.comandos:
            self.comandos.remove(comando)

    def entrar(self, alguien):
        raise NotImplementedError()

    def aceptar(self, visitor):
        raise NotImplementedError()

    def es_armario(self):
        return False

    def es_bomba(self):
        return False

    def es_puerta(self):
        return False

    def es_tunel(self):
        return False

    def es_trampa(self):
        return False

    def es_botiquin(self):
        return False

    def es_zona_radiactiva(self):
        return False

    def es_objeto_juego(self):
        return False

    def es_spawn(self):
        return False

    def recorrer(self, un_bloque):
        raise NotImplementedError()
