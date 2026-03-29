import sys
import threading
import time

# Permite importar desde el directorio actual
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from python_src.creacionales.builder import LaberintoBuilder, Director
from python_src.creacionales.factorias import FactoriaJuego, FactoriaJuegoBombas
from python_src.entes.personaje import Personaje
from python_src.juego.juego import Juego
from python_src.elementos.orientaciones import Norte, Sur, Este, Oeste

def main():
    print("========================================")
    print("Iniciando Juego")
    print("========================================\n")
    
    factoria = FactoriaJuego()
    
    config = {
        'habitaciones': [1, 2],
        'puertas': [
            (1, Sur(), 2, Norte()),
        ],
        'bichos': [
            {'modo': 'agresivo', 'posicion': 2}
        ]
    }
    
    builder = LaberintoBuilder(factoria)
    director = Director(builder)
    director.procesar(config)
    
    juego = Juego()
    personaje = Personaje("PythonHero")
    juego.agregar_personaje(personaje)
    
    juego.lanzar_todos_los_bichos()
    
    print("\n[Mapa del Laberinto via Iterator/Template Method]")
    juego.laberinto.recorrer(lambda x: None)
    
    if len(sys.argv) > 1 and sys.argv[1] == '--test':
        print("\n[INICIANDO SIMULACIÓN DE TEST AUTOMATIZADO]")
        time.sleep(2)
        print("Moviendo al Sur (Habitación 2)...")
        personaje.posicion.ir_al(Sur(), personaje)
        # Dejamos que el bicho agresivo ataque
        time.sleep(3)
        print("Saliendo de la simulación de prueba.")
        juego.muere_personaje()
        return

if __name__ == '__main__':
    main()
