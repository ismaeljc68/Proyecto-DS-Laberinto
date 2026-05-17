import sys
import os
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from creacionales.builder import LaberintoBuilder, Director
from patrones.visitor import VisitorAbrirPuertas, VisitorCerrarPuertas


def main():
    base = os.path.dirname(os.path.abspath(__file__))

  
    #json_main = os.path.join(base, 'lab4Hab4bm2bichosTunel.json')   
    json_main = os.path.join(base, 'lab_demo_patrullero.json')     # Strategy: Patrullero
    #json_main = os.path.join(base, 'lab_demo_trampa_botiquin.json')# Hojas: Trampa + Botiquin
    #json_main = os.path.join(base, 'lab_demo_zona_radiactiva.json')# Decorator: ZonaRadiactiva
    #json_main = os.path.join(base, 'lab_puerta_bloqueada.json')    # State: PIN 1234
    #json_main = os.path.join(base, 'lab_demo_inventario.json')     # Inventario + Comandos
    #json_main = os.path.join(base, 'lab_demo_spawn.json')          # Prototype: Spawn


    if not os.path.exists(json_main):
        print(f"ERROR: no se encontro {json_main}")
        sys.exit(1)

    director = Director()
    director.procesar(json_main)
    juego = director.obtener_juego()
    juego.agregar_personaje('Ismael')

    print("[Visitor: Abrir Puertas]")
    juego.laberinto.aceptar(VisitorAbrirPuertas())
    print("[Visitor: Cerrar Puertas]")
    juego.laberinto.aceptar(VisitorCerrarPuertas())
    print("[Recorrido del Laberinto]")
    juego.laberinto.recorrer(lambda x: None)

    if len(sys.argv) > 1 and sys.argv[1] == '--test':
        print("\n[Modo test: OK]")
        return

    if len(sys.argv) > 1 and sys.argv[1] == '--gui':
        from gui.laberinto_gui import LaberintoGUI
        director2 = Director()
        director2.procesar(json_main)
        j = director2.obtener_juego()
        j.agregar_personaje('Pepe')
        gui = LaberintoGUI(j)
        gui.run()
        return

    print("\n[Lanzando bichos -- Ctrl+C para salir]")
    juego.lanzar_todos_los_bichos()
    try:
        while not juego._fin.is_set():
            juego._fin.wait(timeout=0.5)
    except KeyboardInterrupt:
        pass
    finally:
        juego.terminar_todos_los_bichos()


if __name__ == '__main__':
    main()
