from patrones.comando_base import Comando


class Usar(Comando):
    """Usa un ObjetoJuego del inventario, aplica su efecto y lo consume."""

    def ejecutar(self, alguien):
        obj = self.receptor
        if not alguien.inventario.quitar(obj):
            print(f"{obj} no esta en el inventario.")
            return
        print(f"{alguien} usa {obj}.")
        obj.usar(alguien)
