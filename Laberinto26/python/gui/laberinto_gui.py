import tkinter as tk
import tkinter.messagebox as mb
import tkinter.simpledialog as sd
from collections import deque

from elementos.orientaciones import Norte, Sur, Este, Oeste

CELL = 130
PAD  = 40
WALL_W = 5
DOOR_W = 3


class LaberintoGUI:
    _ORIENTATIONS = [
        (Norte, (-1, 0), 'N'),
        (Sur,   ( 1, 0), 'S'),
        (Este,  ( 0, 1), 'E'),
        (Oeste, ( 0,-1), 'O'),
    ]

    def __init__(self, juego):
        self.juego = juego
        self._positions = {}
        self._compute_positions()

        self.root = tk.Tk()
        self.root.title("Laberinto")
        self.root.resizable(False, False)

        rows = max((r for r, _ in self._positions.values()), default=0) + 1
        cols = max((c for _, c in self._positions.values()), default=0) + 1
        width  = cols * CELL + 2 * PAD
        height = rows * CELL + 2 * PAD + 60

        self.canvas = tk.Canvas(self.root, width=width, height=height, bg='white')
        self.canvas.pack()

        # Linea 1: estado del personaje
        self.status_var = tk.StringVar()
        tk.Label(self.root, textvariable=self.status_var, anchor='w',
                 font=('Arial', 10)).pack(fill=tk.X, padx=6, pady=1)

        # Linea 2: contenido del inventario
        self.inv_var = tk.StringVar()
        tk.Label(self.root, textvariable=self.inv_var, anchor='w',
                 font=('Courier', 10), fg='#1a5276').pack(fill=tk.X, padx=6, pady=1)

        self._ultima_orientacion = None
        self._bind_keys()
        self.draw()
        juego.lanzar_todos_los_bichos()
        self._schedule_poll()

    def _compute_positions(self):
        lab = self.juego.laberinto
        hab1 = lab.obtener_habitacion(1)
        if not hab1:
            return
        queue = deque([(hab1, 0, 0)])
        self._positions[hab1.num] = (0, 0)
        while queue:
            hab, row, col = queue.popleft()
            for orien_cls, (dr, dc), _ in self._ORIENTATIONS:
                elem = hab.obtener_elemento(orien_cls())
                if elem and elem.es_puerta():
                    otro = elem.lado2 if elem.lado1 is hab else elem.lado1
                    if otro and hasattr(otro, 'num') and otro.num not in self._positions:
                        self._positions[otro.num] = (row + dr, col + dc)
                        queue.append((otro, row + dr, col + dc))

    # Emoji por modo de bicho
    _MODO_EMOJI = {
        'Agresivo':   '👹',
        'Perezoso':   '😴',
        'Patrullero': '🚶',
    }

    def _emoji_bicho(self, bicho):
        modo = str(bicho.modo)
        return self._MODO_EMOJI.get(modo, '👾')

    def draw(self):
        self.canvas.delete('all')
        lab = self.juego.laberinto

        # Agrupar bichos vivos por habitacion
        bichos_por_hab = {}
        for b in self.juego.bichos:
            if b.esta_vivo() and b.posicion:
                num = getattr(b.posicion, 'num', None)
                if num is not None:
                    bichos_por_hab.setdefault(num, []).append(b)

        person = self.juego.person
        person_room = getattr(person.posicion, 'num', None) if person and person.posicion else None

        for num, (row, col) in self._positions.items():
            hab = lab.obtener_habitacion(num)
            if not hab:
                continue
            x = PAD + col * CELL
            y = PAD + row * CELL

            fill = '#6fa8dc' if num == person_room else '#d9d9d9'
            self.canvas.create_rectangle(x, y, x + CELL, y + CELL, fill=fill, outline='')
            self.canvas.create_text(x + CELL // 2, y + 20,
                                    text=str(num), font=('Arial', 16, 'bold'))

            sides = {
                'N': ((x, y),        (x + CELL, y)),
                'S': ((x, y + CELL), (x + CELL, y + CELL)),
                'E': ((x + CELL, y), (x + CELL, y + CELL)),
                'O': ((x, y),        (x, y + CELL)),
            }
            for orien_cls, _, label in self._ORIENTATIONS:
                elem = hab.obtener_elemento(orien_cls())
                (x1, y1), (x2, y2) = sides[label]
                if elem is None:
                    pass
                elif elem.es_puerta():
                    if elem.esta_abierta():
                        color, dash = '#27ae60', (8, 5)
                    elif elem.esta_bloqueada():
                        color, dash = '#8e44ad', (4, 4)
                    else:
                        color, dash = '#e74c3c', (8, 5)
                    self.canvas.create_line(x1, y1, x2, y2,
                                            fill=color, width=DOOR_W, dash=dash)
                else:
                    self.canvas.create_line(x1, y1, x2, y2,
                                            fill='#2c3e50', width=WALL_W)

            # Iconos de elementos de la habitacion (abajo)
            icons = []
            for hijo in getattr(hab, 'hijos', []):
                if hijo.es_bomba():             icons.append('💣B')
                elif hijo.es_tunel():           icons.append('🕳T')
                elif hijo.es_armario():         icons.append('🗄A')
                elif hijo.es_trampa():          icons.append('⚠Tr')
                elif hijo.es_botiquin():        icons.append('➕Bq')
                elif hijo.es_zona_radiactiva(): icons.append('☢ZR')
                elif hijo.es_objeto_juego():    icons.append(f'🧪{hijo.nombre[:3]}')
                elif hijo.es_spawn():           icons.append('👾Sp')
            if icons:
                self.canvas.create_text(x + CELL // 2, y + CELL - 16,
                                        text='  '.join(icons),
                                        font=('Arial', 10, 'bold'))

            # Bichos dentro de la habitacion (centro)
            bichos_aqui = bichos_por_hab.get(num, [])
            if bichos_aqui:
                lineas = [f"{self._emoji_bicho(b)} {b.modo}" for b in bichos_aqui]
                self.canvas.create_text(x + CELL // 2, y + CELL // 2,
                                        text='\n'.join(lineas),
                                        font=('Arial', 11, 'bold'),
                                        fill='#c0392b')

        # Barra de estado 1
        pos_info = f"Hab-{person_room}" if person_room else "-"
        vivos = sum(1 for b in self.juego.bichos if b.esta_vivo())
        vidas = person.vidas if person else '?'
        self.status_var.set(
            f"👤 {person}  |  📍 {pos_info}  |  ❤️ Vidas: {vidas}"
            f"  |  👾 Bichos vivos: {vivos}"
            f"  |  [↑↓←→]=mover  [o]=abrir puerta  [c]=cerrar  [g]=coger  [u]=usar")

        # Barra de estado 2: inventario
        if person:
            inv = person.inventario
            if inv.esta_vacio():
                inv_text = f"🎒 Inventario [{len(inv)}/{inv.capacidadMaxima}]: vacio"
            else:
                items = '  |  '.join(str(o) for o in inv.objetos)
                inv_text = f"🎒 Inventario [{len(inv)}/{inv.capacidadMaxima}]: {items}"
        else:
            inv_text = ""
        self.inv_var.set(inv_text)

    def _schedule_poll(self):
        self.root.after(500, self._poll)

    def _poll(self):
        self.draw()
        if self.juego._fin.is_set():
            self._mostrar_fin()
        else:
            self._schedule_poll()

    def _mostrar_fin(self):
        person = self.juego.person
        if person and person.esta_vivo():
            mb.showinfo("Fin del juego", "Ganaste! Todos los bichos han muerto.")
        else:
            mb.showinfo("Fin del juego", "Game Over! Has sido derrotado.")
        self.root.destroy()

    def _bind_keys(self):
        bindings = {'<Up>': Norte, '<Down>': Sur, '<Right>': Este, '<Left>': Oeste}
        for key, orien_cls in bindings.items():
            self.root.bind(key, lambda e, o=orien_cls: self._mover(o()))
        self.root.bind('<o>', lambda e: self._abrir_puerta())
        self.root.bind('<c>', lambda e: self._cerrar_puertas())
        self.root.bind('<g>', lambda e: self._coger_objeto())
        self.root.bind('<u>', lambda e: self._usar_objeto())

    def _mover(self, orientacion):
        if not self.juego.person:
            return
        self._ultima_orientacion = orientacion
        hab = self.juego.person.posicion
        if hab:
            elem = hab.obtener_elemento(orientacion)
            if elem and elem.es_puerta():
                if elem.esta_bloqueada():
                    self._pedir_pin(elem, orientacion)
                    self.draw()
                    return
                elif elem.esta_cerrada():
                    # puerta cerrada: no pasa, recuerda la dirección para que 'o' la abra
                    self.draw()
                    return
        self.juego.person.ir_a(orientacion)
        self.draw()

    def _abrir_puerta(self):
        if not self.juego.person or not self._ultima_orientacion:
            return
        hab = self.juego.person.posicion
        if not hab:
            return
        elem = hab.obtener_elemento(self._ultima_orientacion)
        if elem and elem.es_puerta() and not elem.esta_bloqueada():
            elem.abrir()
        self.draw()

    def _coger_objeto(self):
        person = self.juego.person
        if not person or not person.posicion:
            return
        obj = next((h for h in getattr(person.posicion, 'hijos', [])
                    if h.es_objeto_juego()), None)
        if obj:
            from patrones.coger import Coger
            Coger(obj).ejecutar(person)
        else:
            mb.showinfo("Inventario", "No hay objetos en esta habitacion.")
        self.draw()

    def _usar_objeto(self):
        person = self.juego.person
        if not person:
            return
        if person.inventario.esta_vacio():
            mb.showinfo("Inventario", "El inventario esta vacio.")
            return
        from patrones.usar import Usar
        Usar(person.inventario.objetos[0]).ejecutar(person)
        self.draw()

    def _pedir_pin(self, puerta, orientacion):
        pin = sd.askstring("Puerta bloqueada", "Introduce el PIN:", parent=self.root)
        if pin is not None:
            puerta.desbloquear(pin)
            if puerta.esta_abierta() and self.juego.person:
                self.juego.person.ir_a(orientacion)

    def _cerrar_puertas(self):
        self.juego.cerrar_puertas()
        self.draw()

    def run(self):
        self.root.mainloop()
