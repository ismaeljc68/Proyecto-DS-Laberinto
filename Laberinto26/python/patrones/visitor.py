class Visitor:
    def visitar_habitacion(self, habitacion): pass
    def visitar_armario(self, armario): pass
    def visitar_pared(self, pared): pass
    def visitar_puerta(self, puerta): pass
    def visitar_bomba(self, bomba): pass
    def visitar_tunel(self, tunel): pass
    def visitar_trampa(self, trampa): pass
    def visitar_botiquin(self, botiquin): pass
    def visitar_zona_radiactiva(self, zona): pass
    def visitar_objeto_juego(self, objeto): pass
    def visitar_spawn(self, spawn): pass


from patrones.visitor_abrir_puertas import VisitorAbrirPuertas
from patrones.visitor_cerrar_puertas import VisitorCerrarPuertas
