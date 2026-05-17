# Laberinto26 — Diseño de Software

Juego laberinto en python

## Ejecutar

```bash
# Consola (demo completa)
python Laberinto26/python/main.py

# Comprobacion rapida sin interfaz ni hilos
python Laberinto26/python/main.py --test

# Interfaz grafica 
python Laberinto26/python/main.py --gui

# Tests (46 tests)
python -m unittest discover -s Laberinto26/python/tests -p "test_laberinto.py" -v
```

## Seleccion de laberinto

En `main.py` hay un bloque con varias lineas comentadas. Descomentar la que se quiera usar:

```python
json_main = os.path.join(base, 'lab4Hab4bm2bichosTunel.json')     # completo
# json_main = os.path.join(base, 'lab_demo_patrullero.json')
# json_main = os.path.join(base, 'lab_demo_trampa_botiquin.json')
# json_main = os.path.join(base, 'lab_demo_zona_radiactiva.json')
# json_main = os.path.join(base, 'lab_demo_inventario.json')
# json_main = os.path.join(base, 'lab_demo_spawn.json')
# json_main = os.path.join(base, 'lab_puerta_bloqueada.json')
```

## Controles de la interfaz grafica

| Tecla | Accion |
|-------|--------|
| Flechas | Moverse |
| `o` | Abrir la puerta en la direccion del ultimo movimiento |
| `c` | Cerrar la puerta en la direccion del ultimo movimiento |
| `g` | Coger el primer objeto de la habitacion actual |
| `u` | Usar el primer objeto del inventario |

Al intentar entrar en una habitacion con puerta bloqueada aparece un dialogo PIN. Si el PIN es correcto, la puerta se abre y el personaje entra.

## Formato del JSON de configuracion

```json
{
  "forma": "poligono4",
  "laberinto": [
    {"tipo": "habitacion", "num": 1, "hijos": [
      {"tipo": "bomba"},
      {"tipo": "tunel"},
      {"tipo": "trampa"},
      {"tipo": "botiquin"},
      {"tipo": "zona_radiactiva"},
      {"tipo": "armario", "num": 10},
      {"tipo": "spawn", "modo": "Agresivo", "vidas": 50},
      {"tipo": "objeto_juego", "nombre": "Llave Maestra", "victoria": true}
    ]},
    {"tipo": "habitacion", "num": 2}
  ],
  "puertas": [
    [1, "Sur", 2, "Norte"],
    [2, "Sur", 3, "Norte", "1234"]
  ],
  "bichos": [
    {"modo": "Agresivo",   "posicion": 1},
    {"modo": "Perezoso",   "posicion": 2},
    {"modo": "Patrullero", "posicion": 3}
  ]
}
```

- `forma`: `"poligono4"` (Norte/Sur/Este/Oeste) o `"rombo"` (Noreste/Noroeste/Sureste/Suroeste).
- Puertas con 5 elementos: el quinto es el PIN para `PuertaBloqueada`.
- `"victoria": true` en `objeto_juego`: cogerlo gana la partida.

## Extensiones implementadas

| Extension | Patron | Archivo(s) clave |
|-----------|--------|-----------------|
| Patrullero | Strategy | `entes/patrullero.py` |
| Trampa | Composite (Hoja) | `elementos/trampa.py` |
| Botiquin | Composite (Hoja) | `elementos/botiquin.py` |
| ZonaRadiactiva | Decorator | `elementos/zona_radiactiva.py` |
| PuertaBloqueada | State | `patrones/bloqueada.py` |
| Inventario | Command (Coger/Usar) | `patrones/coger.py`, `patrones/usar.py`, `entes/inventario.py` |
| Spawn + Prototipo | Prototype | `elementos/spawn.py`, `entes/bicho.py` |

### Patrullero

Modo de bicho que alterna entre dos habitaciones contiguas. A diferencia de `Agresivo` (duerme 1 s) y `Perezoso` (duerme 3 s), el `Patrullero` mantiene una lista de posiciones y recorre el camino de ida y vuelta.

### Trampa y Botiquin

Ambos se activan automaticamente al entrar en la habitacion que los contiene:
- `Trampa`: quita vidas al personaje.
- `Botiquin`: restaura vidas al personaje.

### ZonaRadiactiva

Decorator sobre otro `ElementoMapa`. Al entrar, quita vidas al personaje y, mientras permanezca en la habitacion, aplica dano adicional cada 2 segundos mediante un `threading.Timer` que se reprograma a si mismo.

### PuertaBloqueada

Tercer estado de `Puerta` (ademas de `Abierta` y `Cerrada`). El estado `Bloqueada` guarda un PIN; si el intento coincide, la puerta pasa directamente a `Abierta`.

### Inventario

El personaje tiene un `Inventario` con capacidad limitada. Los objetos del laberinto tienen el comando `Coger` asociado (tecla `g`). Los objetos del inventario pueden tener el comando `Usar` (tecla `u`). Coger un objeto con `"victoria": true` gana la partida.

### Spawn y Prototipo

Un `Spawn` es una hoja del laberinto que guarda un `Bicho` molde. Cuando el personaje entra en la habitacion, el Spawn llama a `molde.clonar()` (`copy.deepcopy`) para generar un bicho nuevo, lo coloca en la habitacion y lo lanza en su propio hilo.

## Condiciones de fin de juego

- **Gana el personaje**: todos los bichos mueren, o el personaje coge un objeto con `"victoria": true`.
- **Pierde el personaje**: sus vidas llegan a 0.

## Tests

```
python -m unittest discover -s Laberinto26/python/tests -p "test_laberinto.py" -v
```

46 tests organizados en clases:

| Clase de test | Que comprueba |
|---------------|---------------|
| `TestLaberinto` | Estructura basica: habitaciones, pared, puerta, tunel, armario |
| `TestLaberintoRombo` | Laberinto con forma rombo y orientaciones diagonales |
| `TestLaberinto4Hab` | Laberinto de 4 habitaciones con bomba y bicho |
| `TestModo` | Modos de bicho: Agresivo, Perezoso, Patrullero |
| `TestPuertaBloqueada` | Creacion, bloqueo, PIN correcto/incorrecto |
| `TestInventario` | Capacidad, coger, usar, objeto victoria |
| `TestSpawn` | Clonacion del molde, independencia de clones, integracion con Juego |
