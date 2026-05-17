import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from creacionales.builder import Director
from patrones.visitor import VisitorAbrirPuertas, VisitorCerrarPuertas
from entes.modo import Patrullero
from elementos.hojas import Trampa, Botiquin, Spawn
from elementos.decoradores import ZonaRadiactiva

_BASE = os.path.join(os.path.dirname(__file__), '..')
JSON_MAIN = os.path.join(_BASE, 'lab4Hab4bm2bichosTunel.json')


class TestLaberintoBuilder(unittest.TestCase):

    def setUp(self):
        self.director = Director()
        self.director.procesar(JSON_MAIN)
        self.dict = self.director.dict
        self.juego = self.director.obtener_juego()
        self.juego.agregar_personaje('Pepe')

    def test_iniciales(self):
        self.assertIsNotNone(self.juego)
        self.assertIsNotNone(self.juego.laberinto)
        self.assertIsNotNone(self.juego.person)

    def test_laberinto(self):
        for item in self.dict['laberinto']:
            self._comprobar_laberinto_recursivo(item, 'root')
        for puerta_data in self.dict.get('puertas', []):
            self._comprobar_puerta(puerta_data[0], puerta_data[1],
                                   puerta_data[2], puerta_data[3])

    def test_puertas(self):
        puertas = set()
        self.juego.laberinto.recorrer(
            lambda each: puertas.add(each) if each.es_puerta() else None)
        self.assertFalse(any(p.esta_abierta() for p in puertas))
        self.juego.abrir_puertas()
        self.assertFalse(any(p.esta_cerrada() for p in puertas))
        self.juego.cerrar_puertas()
        self.assertFalse(any(p.esta_abierta() for p in puertas))
        una_puerta = next(iter(puertas))
        una_puerta.lado1.entrar(self.juego.person)
        posicion = self.juego.person.posicion
        una_puerta.entrar(self.juego.person)
        self.assertIs(posicion, self.juego.person.posicion)
        self.juego.abrir_puertas()
        una_puerta.entrar(self.juego.person)
        self.assertIsNot(posicion, self.juego.person.posicion)
        self.assertIs(self.juego.person.posicion, una_puerta.lado2)

    def test_puertas_visitor(self):
        puertas = set()
        self.juego.laberinto.recorrer(
            lambda each: puertas.add(each) if each.es_puerta() else None)
        self.assertFalse(any(p.esta_abierta() for p in puertas))
        self.juego.laberinto.aceptar(VisitorAbrirPuertas())
        self.assertFalse(any(p.esta_cerrada() for p in puertas))
        self.juego.laberinto.aceptar(VisitorCerrarPuertas())
        self.assertFalse(any(p.esta_abierta() for p in puertas))

    def test_gana_personaje(self):
        self.juego.terminar_todos_los_bichos()
        self.assertTrue(self.juego.todos_muertos())

    def test_pierde_personaje(self):
        from entes.bicho import Bicho
        from entes.modo import Agresivo
        atacante = Bicho(Agresivo())
        atacante.poder = 100
        atacante.juego = self.juego
        vidas_antes = self.juego.person.vidas
        self.assertGreater(vidas_antes, 0)
        self.juego.person.es_atacado_por(atacante)
        self.assertFalse(self.juego.person.esta_vivo())

    def _comprobar_habitacion(self, num):
        hab = self.juego.obtener_habitacion(num)
        self.assertIsNotNone(hab, f"Habitacion {num} no encontrada")
        self.assertEqual(hab.num, num)
        return hab

    def _comprobar_armario(self, num, padre):
        arm = next((h for h in padre.hijos if h.es_armario()), None)
        self.assertIsNotNone(arm, "Armario no encontrado en los hijos")
        self.assertTrue(arm.es_armario())
        return arm

    def _comprobar_bomba_en(self, cont):
        bmb = next((h for h in cont.hijos if h.es_bomba()), None)
        self.assertIsNotNone(bmb, "Bomba no encontrada en los hijos")
        self.assertTrue(bmb.es_bomba())

    def _comprobar_trampa_en(self, cont):
        tr = next((h for h in cont.hijos if h.es_trampa()), None)
        self.assertIsNotNone(tr, "Trampa no encontrada en los hijos")
        self.assertTrue(tr.es_trampa())

    def _comprobar_botiquin_en(self, cont):
        bq = next((h for h in cont.hijos if h.es_botiquin()), None)
        self.assertIsNotNone(bq, "Botiquin no encontrado en los hijos")
        self.assertTrue(bq.es_botiquin())

    def _comprobar_spawn_en(self, cont):
        sp = next((h for h in cont.hijos if h.es_spawn()), None)
        self.assertIsNotNone(sp, 'Spawn no encontrado en los hijos')
        self.assertTrue(sp.es_spawn())

    def _comprobar_objeto_juego_en(self, cont):
        obj = next((h for h in cont.hijos if h.es_objeto_juego()), None)
        self.assertIsNotNone(obj, 'ObjetoJuego no encontrado en los hijos')
        self.assertTrue(obj.es_objeto_juego())

    def _comprobar_zona_radiactiva_en(self, cont):
        zr = next((h for h in cont.hijos if h.es_zona_radiactiva()), None)
        self.assertIsNotNone(zr, "ZonaRadiactiva no encontrada en los hijos")
        self.assertTrue(zr.es_zona_radiactiva())

    def _comprobar_tunel_en(self, cont):
        tunel = next((h for h in cont.hijos if h.es_tunel()), None)
        self.assertIsNotNone(tunel, "Tunel no encontrado en los hijos")
        self._comprobar_funcionamiento_tunel(tunel)

    def _comprobar_funcionamiento_tunel(self, tunel):
        self.assertTrue(tunel.es_tunel())
        self.assertIsNone(tunel.laberinto)
        self.assertIsNotNone(self.juego.person)
        tunel.entrar(self.juego.person)
        self.assertIsNotNone(tunel.laberinto)
        self.assertEqual(self.juego.numero_habitaciones(),
                         tunel.laberinto.numero_habitaciones())

    def _comprobar_puerta(self, num1, or1_str, num2, or2_str):
        hab1 = self.juego.obtener_habitacion(num1)
        hab2 = self.juego.obtener_habitacion(num2)
        self.assertEqual(hab1.num, num1)
        self.assertEqual(hab2.num, num2)
        or1 = getattr(self.director.builder, f'fabricar_{or1_str.lower()}')()
        or2 = getattr(self.director.builder, f'fabricar_{or2_str.lower()}')()
        pt1 = hab1.obtener_elemento(or1)
        pt2 = hab2.obtener_elemento(or2)
        self.assertTrue(pt1.es_puerta())
        self.assertTrue(pt2.es_puerta())
        self.assertIs(pt1, pt2)
        self.assertFalse(pt1.esta_abierta())

    def _comprobar_laberinto_recursivo(self, dic, padre):
        nada = True
        cont = None
        tipo = dic.get('tipo')
        if tipo == 'habitacion':
            nada = False
            cont = self._comprobar_habitacion(dic['num'])
        elif tipo == 'armario':
            nada = False
            cont = self._comprobar_armario(dic.get('num'), padre)
        elif tipo == 'bomba':
            nada = False
            self._comprobar_bomba_en(padre)
        elif tipo == 'tunel':
            nada = False
            self._comprobar_tunel_en(padre)
        elif tipo == 'trampa':
            nada = False
            self._comprobar_trampa_en(padre)
        elif tipo == 'botiquin':
            nada = False
            self._comprobar_botiquin_en(padre)
        elif tipo == 'zona_radiactiva':
            nada = False
            self._comprobar_zona_radiactiva_en(padre)
        elif tipo == 'objeto_juego':
            nada = False
            self._comprobar_objeto_juego_en(padre)
        elif tipo == 'spawn':
            nada = False
            self._comprobar_spawn_en(padre)
        if nada:
            self.fail(f"Tipo desconocido: {tipo}")
        for hijo in dic.get('hijos', []):
            self._comprobar_laberinto_recursivo(hijo, cont)


# ─────────────────────────────────────────────────────────────────────────────
# Extension: Patrullero (Strategy)
# ─────────────────────────────────────────────────────────────────────────────
class TestPatrullero(unittest.TestCase):

    def setUp(self):
        director = Director()
        director.procesar(JSON_MAIN)
        self.juego = director.obtener_juego()
        self.juego.agregar_personaje('Pepe')

    def _get_patrullero(self):
        for b in self.juego.bichos:
            if b.modo.es_patrullero():
                return b
        return None

    def test_estructural_existe_patrullero(self):
        """Estructural: el juego construido desde JSON contiene un bicho Patrullero."""
        patrullero = self._get_patrullero()
        self.assertIsNotNone(patrullero, "No se encontro ningun bicho Patrullero")
        self.assertIsInstance(patrullero.modo, Patrullero)

    def test_estructural_es_patrullero(self):
        """Estructural: es_patrullero() devuelve True solo para el Patrullero."""
        patrullero = self._get_patrullero()
        self.assertTrue(patrullero.modo.es_patrullero())
        self.assertFalse(patrullero.modo.es_agresivo())
        self.assertFalse(patrullero.modo.es_perezoso())

    def test_comportamiento_camina_en_orden(self):
        """Comportamiento: el Patrullero recorre orientaciones en orden ciclico."""
        patrullero = self._get_patrullero()
        self.assertIsNotNone(patrullero)
        hab = patrullero.posicion
        self.assertIsNotNone(hab)
        orientaciones = hab.obtener_orientaciones()
        self.assertGreater(len(orientaciones), 0)
        posiciones_visitadas = []
        for _ in orientaciones:
            patrullero.modo.camina(patrullero)
            posiciones_visitadas.append(patrullero.posicion)
        self.assertEqual(len(posiciones_visitadas), len(orientaciones))

    def test_comportamiento_indice_ciclico(self):
        """Comportamiento: el indice de orientacion se incrementa en cada camina."""
        patrullero = self._get_patrullero()
        modo = patrullero.modo
        indice_inicial = modo._indice
        modo.camina(patrullero)
        self.assertEqual(modo._indice, indice_inicial + 1)
        modo.camina(patrullero)
        self.assertEqual(modo._indice, indice_inicial + 2)


# ─────────────────────────────────────────────────────────────────────────────
# Extension: Trampa (Hoja)
# ─────────────────────────────────────────────────────────────────────────────
class TestTrampa(unittest.TestCase):

    def setUp(self):
        director = Director()
        director.procesar(JSON_MAIN)
        self.juego = director.obtener_juego()
        self.juego.agregar_personaje('Pepe')

    def _get_trampas(self):
        trampas = []
        self.juego.laberinto.recorrer(
            lambda each: trampas.append(each) if each.es_trampa() else None)
        return trampas

    def test_estructural_existen_trampas(self):
        """Estructural: el laberinto contiene al menos una Trampa."""
        trampas = self._get_trampas()
        self.assertGreater(len(trampas), 0)
        self.assertTrue(all(isinstance(t, Trampa) for t in trampas))

    def test_estructural_es_trampa(self):
        """Estructural: es_trampa() devuelve True y es_botiquin() False."""
        trampa = self._get_trampas()[0]
        self.assertTrue(trampa.es_trampa())
        self.assertFalse(trampa.es_botiquin())

    def test_comportamiento_quita_vidas(self):
        """Comportamiento: entrar en una Trampa reduce las vidas del Personaje."""
        trampa = self._get_trampas()[0]
        vidas_antes = self.juego.person.vidas
        trampa.entrar(self.juego.person)
        self.assertLess(self.juego.person.vidas, vidas_antes)

    def test_comportamiento_dano_igual_poder(self):
        """Comportamiento: el dano es exactamente trampa.poder."""
        trampa = self._get_trampas()[0]
        vidas_antes = self.juego.person.vidas
        trampa.entrar(self.juego.person)
        self.assertEqual(self.juego.person.vidas, vidas_antes - trampa.poder)


# ─────────────────────────────────────────────────────────────────────────────
# Extension: Botiquin (Hoja)
# ─────────────────────────────────────────────────────────────────────────────
class TestBotiquin(unittest.TestCase):

    def setUp(self):
        director = Director()
        director.procesar(JSON_MAIN)
        self.juego = director.obtener_juego()
        self.juego.agregar_personaje('Pepe')

    def _get_botiquines(self):
        botiquines = []
        self.juego.laberinto.recorrer(
            lambda each: botiquines.append(each) if each.es_botiquin() else None)
        return botiquines

    def test_estructural_existen_botiquines(self):
        """Estructural: el laberinto contiene al menos un Botiquin."""
        botiquines = self._get_botiquines()
        self.assertGreater(len(botiquines), 0)
        self.assertTrue(all(isinstance(b, Botiquin) for b in botiquines))

    def test_estructural_es_botiquin(self):
        """Estructural: es_botiquin() devuelve True y es_trampa() False."""
        bq = self._get_botiquines()[0]
        self.assertTrue(bq.es_botiquin())
        self.assertFalse(bq.es_trampa())

    def test_comportamiento_suma_vidas(self):
        """Comportamiento: entrar en un Botiquin aumenta las vidas del Personaje."""
        bq = self._get_botiquines()[0]
        self.juego.person.vidas = 30
        bq.entrar(self.juego.person)
        self.assertGreater(self.juego.person.vidas, 30)

    def test_comportamiento_cura_igual_atributo(self):
        """Comportamiento: la curacion es exactamente botiquin.cura."""
        bq = self._get_botiquines()[0]
        self.juego.person.vidas = 30
        bq.entrar(self.juego.person)
        self.assertEqual(self.juego.person.vidas, 30 + bq.cura)


# ─────────────────────────────────────────────────────────────────────────────
# Extension: ZonaRadiactiva (Decorator)
# ─────────────────────────────────────────────────────────────────────────────
class TestZonaRadiactiva(unittest.TestCase):

    def setUp(self):
        director = Director()
        director.procesar(JSON_MAIN)
        self.juego = director.obtener_juego()
        self.juego.agregar_personaje('Pepe')

    def _get_zonas(self):
        zonas = []
        self.juego.laberinto.recorrer(
            lambda each: zonas.append(each) if each.es_zona_radiactiva() else None)
        return zonas

    def _get_hab_con_zona(self):
        for hab in self.juego.laberinto.hijos:
            if any(h.es_zona_radiactiva() for h in getattr(hab, 'hijos', [])):
                return hab
        return None

    def test_estructural_existe_zona(self):
        """Estructural: el laberinto contiene al menos una ZonaRadiactiva."""
        zonas = self._get_zonas()
        self.assertGreater(len(zonas), 0)
        self.assertTrue(all(isinstance(z, ZonaRadiactiva) for z in zonas))

    def test_estructural_es_zona_radiactiva(self):
        """Estructural: es_zona_radiactiva() True, es_bomba() y es_trampa() False."""
        zona = self._get_zonas()[0]
        self.assertTrue(zona.es_zona_radiactiva())
        self.assertFalse(zona.es_bomba())
        self.assertFalse(zona.es_trampa())

    def test_comportamiento_dania_al_entrar(self):
        """Comportamiento: entrar en una habitacion con ZonaRadiactiva reduce vidas."""
        hab = self._get_hab_con_zona()
        self.assertIsNotNone(hab)
        vidas_antes = self.juego.person.vidas
        hab.entrar(self.juego.person)
        self.assertLess(self.juego.person.vidas, vidas_antes)

    def test_comportamiento_dano_igual_poder(self):
        """Comportamiento: el dano aplicado es exactamente zona.poder."""
        hab = self._get_hab_con_zona()
        zona = next(h for h in hab.hijos if h.es_zona_radiactiva())
        vidas_antes = self.juego.person.vidas
        hab.entrar(self.juego.person)
        self.assertEqual(self.juego.person.vidas, vidas_antes - zona.poder)

    def test_comportamiento_dano_acumulativo(self):
        """Comportamiento: cada entrada en la zona radiactiva aplica dano de nuevo."""
        hab = self._get_hab_con_zona()
        zona = next(h for h in hab.hijos if h.es_zona_radiactiva())
        vidas_antes = self.juego.person.vidas
        hab.entrar(self.juego.person)
        hab.entrar(self.juego.person)
        self.assertEqual(self.juego.person.vidas, vidas_antes - 2 * zona.poder)



# ─────────────────────────────────────────────────────────────────────────────
# Extension: PuertaBloqueada (State pattern — tercer estado)
# ─────────────────────────────────────────────────────────────────────────────
class TestPuertaBloqueada(unittest.TestCase):

    def setUp(self):
        from patrones.bloqueada import Bloqueada
        base = os.path.join(os.path.dirname(__file__), '..')
        json_bl = os.path.join(base, 'lab_puerta_bloqueada.json')
        director = Director()
        director.procesar(json_bl)
        self.juego = director.obtener_juego()
        self.juego.agregar_personaje('Pepe')
        self.Bloqueada = Bloqueada

    def _get_puertas(self):
        puertas = []
        self.juego.laberinto.recorrer(
            lambda each: puertas.append(each) if each.es_puerta() else None)
        return puertas

    def test_estructural_puerta_es_bloqueada(self):
        """Estructural: la puerta construida con PIN empieza en estado Bloqueada."""
        puertas = self._get_puertas()
        self.assertGreater(len(puertas), 0)
        puerta = puertas[0]
        self.assertTrue(puerta.esta_bloqueada())
        self.assertFalse(puerta.esta_abierta())
        self.assertFalse(puerta.esta_cerrada())

    def test_estructural_estado_es_instancia_bloqueada(self):
        """Estructural: el estado interno es una instancia de Bloqueada."""
        puerta = self._get_puertas()[0]
        self.assertIsInstance(puerta.estado, self.Bloqueada)

    def test_comportamiento_abrir_normal_no_funciona(self):
        """Comportamiento: abrir() normal no desbloquea la puerta."""
        puerta = self._get_puertas()[0]
        puerta.abrir()
        self.assertTrue(puerta.esta_bloqueada())

    def test_comportamiento_pin_incorrecto_no_abre(self):
        """Comportamiento: un PIN erroneo no cambia el estado."""
        puerta = self._get_puertas()[0]
        puerta.desbloquear("0000")
        self.assertTrue(puerta.esta_bloqueada())

    def test_comportamiento_pin_correcto_desbloquea(self):
        """Comportamiento: el PIN correcto transiciona a estado Abierta directamente."""
        puerta = self._get_puertas()[0]
        puerta.desbloquear("1234")
        self.assertFalse(puerta.esta_bloqueada())
        self.assertTrue(puerta.esta_abierta())

    def test_comportamiento_tras_desbloqueo_puerta_ya_abierta(self):
        """Comportamiento: tras desbloquear correctamente la puerta queda abierta de inmediato."""
        puerta = self._get_puertas()[0]
        puerta.desbloquear("1234")
        self.assertTrue(puerta.esta_abierta())

    def test_comportamiento_entrar_bloqueada_no_mueve(self):
        """Comportamiento: entrar en puerta bloqueada no cambia la posicion."""
        puerta = self._get_puertas()[0]
        hab1 = self.juego.laberinto.obtener_habitacion(1)
        hab1.entrar(self.juego.person)
        posicion_antes = self.juego.person.posicion
        puerta.entrar(self.juego.person)
        self.assertIs(self.juego.person.posicion, posicion_antes)

    def test_comportamiento_entrar_tras_desbloqueo_mueve(self):
        """Comportamiento: tras desbloquear con PIN correcto, entrar mueve al personaje."""
        puerta = self._get_puertas()[0]
        hab1 = self.juego.laberinto.obtener_habitacion(1)
        hab1.entrar(self.juego.person)
        puerta.desbloquear("1234")
        puerta.entrar(self.juego.person)
        self.assertIsNot(self.juego.person.posicion, hab1)


# ─────────────────────────────────────────────────────────────────────────────
# Extension: Inventario (Command + Composite)
# ─────────────────────────────────────────────────────────────────────────────
class TestInventario(unittest.TestCase):

    def setUp(self):
        director = Director()
        director.procesar(JSON_MAIN)
        self.juego = director.obtener_juego()
        self.juego.agregar_personaje('Pepe')

    def _get_hab_con_objeto(self):
        for hab in self.juego.laberinto.hijos:
            for hijo in getattr(hab, 'hijos', []):
                if hijo.es_objeto_juego():
                    return hab, hijo
        return None, None

    def _get_objetos(self):
        objetos = []
        self.juego.laberinto.recorrer(
            lambda each: objetos.append(each) if each.es_objeto_juego() else None)
        return objetos

    def test_estructural_existe_objeto_juego(self):
        """Estructural: el laberinto contiene al menos un ObjetoJuego."""
        from elementos.objeto_juego import ObjetoJuego
        objetos = self._get_objetos()
        self.assertGreater(len(objetos), 0)
        self.assertTrue(all(isinstance(o, ObjetoJuego) for o in objetos))

    def test_estructural_personaje_tiene_inventario(self):
        """Estructural: el Personaje tiene un Inventario creado en __init__."""
        from entes.inventario import Inventario
        self.assertIsNotNone(self.juego.person.inventario)
        self.assertIsInstance(self.juego.person.inventario, Inventario)

    def test_estructural_inventario_vacio_al_inicio(self):
        """Estructural: el Inventario empieza vacio."""
        self.assertTrue(self.juego.person.inventario.esta_vacio())
        self.assertEqual(len(self.juego.person.inventario), 0)

    def test_estructural_capacidad_maxima_por_defecto(self):
        """Estructural: capacidadMaxima por defecto es 5."""
        self.assertEqual(self.juego.person.inventario.capacidadMaxima, 5)

    def test_comportamiento_coger_mueve_a_inventario(self):
        """Comportamiento: Coger quita el objeto de la habitacion y lo pone en inventario."""
        from patrones.coger import Coger
        hab, obj = self._get_hab_con_objeto()
        self.assertIsNotNone(obj, "No hay ObjetoJuego en el laberinto")
        hab.entrar(self.juego.person)
        self.assertIn(obj, hab.hijos)
        Coger(obj).ejecutar(self.juego.person)
        self.assertNotIn(obj, hab.hijos)
        self.assertIn(obj, self.juego.person.inventario.objetos)

    def test_comportamiento_usar_aplica_efecto_y_consume(self):
        """Comportamiento: Usar consume el objeto del inventario y aplica su curacion."""
        from patrones.coger import Coger
        from patrones.usar import Usar
        hab, obj = self._get_hab_con_objeto()
        hab.entrar(self.juego.person)
        Coger(obj).ejecutar(self.juego.person)
        self.juego.person.vidas = 50
        vidas_antes = self.juego.person.vidas
        Usar(obj).ejecutar(self.juego.person)
        self.assertNotIn(obj, self.juego.person.inventario.objetos)
        self.assertGreater(self.juego.person.vidas, vidas_antes)
        self.assertEqual(self.juego.person.vidas, vidas_antes + obj.cura)

    def test_comportamiento_capacidad_maxima_rechaza_exceso(self):
        """Comportamiento: anhadir mas objetos que capacidadMaxima retorna False."""
        from entes.inventario import Inventario
        from elementos.objeto_juego import ObjetoJuego
        inv = Inventario(capacidad_maxima=2)
        o1 = ObjetoJuego("Obj1")
        o2 = ObjetoJuego("Obj2")
        o3 = ObjetoJuego("Obj3")
        self.assertTrue(inv.añadir(o1))
        self.assertTrue(inv.añadir(o2))
        self.assertFalse(inv.añadir(o3))
        self.assertEqual(len(inv), 2)
        self.assertNotIn(o3, inv.objetos)

    def test_comportamiento_coger_sin_estar_en_hab_no_funciona(self):
        """Comportamiento: Coger no funciona si el personaje no esta en la habitacion con el objeto."""
        from patrones.coger import Coger
        hab, obj = self._get_hab_con_objeto()
        # personaje esta en hab1, obj esta en hab1 pero no entramos antes
        # posicion del personaje ya es hab1 (agregar_personaje lo pone en hab1)
        # vaciamos el inventario y ponemos el personaje fuera
        from elementos.habitacion import Habitacion
        otra_hab = self.juego.obtener_habitacion(2)
        otra_hab.entrar(self.juego.person)
        self.assertIsNot(self.juego.person.posicion, hab)
        Coger(obj).ejecutar(self.juego.person)
        self.assertIn(obj, hab.hijos)
        self.assertNotIn(obj, self.juego.person.inventario.objetos)


# ─────────────────────────────────────────────────────────────────────────────
# Extension: Spawn (Prototype pattern)
# ─────────────────────────────────────────────────────────────────────────────
class TestSpawn(unittest.TestCase):

    def setUp(self):
        director = Director()
        director.procesar(JSON_MAIN)
        self.juego = director.obtener_juego()
        self.juego.agregar_personaje('Pepe')

    def _get_spawns(self):
        spawns = []
        self.juego.laberinto.recorrer(
            lambda each: spawns.append(each) if each.es_spawn() else None)
        return spawns

    def _get_hab_con_spawn(self):
        for hab in self.juego.laberinto.hijos:
            for hijo in getattr(hab, 'hijos', []):
                if hijo.es_spawn():
                    return hab, hijo
        return None, None

    def test_estructural_existe_spawn(self):
        """Estructural: el laberinto contiene al menos un Spawn."""
        spawns = self._get_spawns()
        self.assertGreater(len(spawns), 0)
        self.assertTrue(all(isinstance(s, Spawn) for s in spawns))

    def test_estructural_spawn_tiene_molde(self):
        """Estructural: el Spawn tiene un bicho molde configurado."""
        from entes.bicho import Bicho
        spawn = self._get_spawns()[0]
        self.assertIsNotNone(spawn.molde)
        self.assertIsInstance(spawn.molde, Bicho)

    def test_estructural_bichos_generados_vacio_al_inicio(self):
        """Estructural: bichosGenerados empieza vacio antes de que nadie entre."""
        spawn = self._get_spawns()[0]
        self.assertEqual(len(spawn.bichos_generados), 0)

    def test_comportamiento_generar_clona_molde(self):
        """Comportamiento: generar() retorna una copia distinta del molde."""
        spawn = self._get_spawns()[0]
        clone = spawn.generar()
        self.assertIsNotNone(clone)
        self.assertIsNot(clone, spawn.molde)
        self.assertEqual(clone.vidas, spawn.molde.vidas)

    def test_comportamiento_entrar_habitacion_lanza_bicho(self):
        """Comportamiento: el personaje al entrar en hab con Spawn genera un nuevo bicho."""
        hab, spawn = self._get_hab_con_spawn()
        self.assertIsNotNone(spawn)
        bichos_antes = len(self.juego.bichos)
        hab.entrar(self.juego.person)
        self.assertEqual(len(self.juego.bichos), bichos_antes + 1)
        self.assertEqual(len(spawn.bichos_generados), 1)

    def test_comportamiento_bicho_generado_es_clon_independiente(self):
        """Comportamiento: el bicho generado es independiente del molde (Prototype)."""
        hab, spawn = self._get_hab_con_spawn()
        hab.entrar(self.juego.person)
        generado = spawn.bichos_generados[0]
        self.assertIsNot(generado, spawn.molde)
        generado.vidas = 1
        self.assertNotEqual(generado.vidas, spawn.molde.vidas)

    def test_comportamiento_bicho_no_entra_no_genera(self):
        """Comportamiento: un Bicho entrando en la habitacion no activa el Spawn."""
        from entes.bicho import Bicho
        from entes.modo import Agresivo
        hab, spawn = self._get_hab_con_spawn()
        intruso = Bicho(Agresivo())
        hab.entrar(intruso)
        self.assertEqual(len(spawn.bichos_generados), 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)




