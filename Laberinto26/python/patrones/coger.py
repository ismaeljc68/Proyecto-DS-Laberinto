from patrones.comando_base import Comando


class Coger(Comando):
    """Recoge un ObjetoJuego de la habitacion actual y lo mete en el inventario."""

    def ejecutar(self, alguien):
        obj = self.receptor
        hab = alguien.posicion
        if hab is None or obj not in getattr(hab, 'hijos', []):
            print(f"{obj} no esta en la habitacion actual.")
            return
        if alguien.inventario.añadir(obj):
            hab.eliminar_hijo(obj)
            print(f"{alguien} coge {obj}.")
            if obj.es_victoria and alguien.juego:
                alguien.juego.gana_personaje()
