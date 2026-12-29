"""El juego, ejecutado en nuestro emulador (tools/maquina.py). Hacen falta las tres ROM de un MSX2 (MSX2_ROMS), numpy y PIL."""
import os
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "tools"))
import numpy as np  # noqa: E402
import escenas as E  # noqa: E402
import formatos as F  # noqa: E402
import partida as P  # noqa: E402
import sonidos  # noqa: E402

N = P.N


class ATruco(unittest.TestCase):
    def test_opera(self):
        """Desde el BASIC: vidas sin fin, y fuera 17 tipos de enemigos. Con un 2, solo las vidas"""
        for n, quita in ((19, set(F.M[0x6162:0x6173])), (2, set())):
            t = P.TRUCO
            P.TRUCO = t[:2] + ("POKE&HD005,%d" % n,) + t[3:]
            try:
                P.con_el_truco()
            finally:
                P.TRUCO = t
            g = P.partida()
            self.assertEqual({k for k in range(56) if g.w(F.TIPOS + 2 * k) == 0x6161}, quita)
            g.llama(N["pierde_vida"])
            self.assertEqual(g.lee(P.VIDAS), 7)
        P.BASE.clear()


class Dibujos(unittest.TestCase):
    def test_las_salas_en_la_pantalla(self):
        """Las 62, recien pintadas por el juego, contra las imagenes de la web sin gente: 0 puntos distintos."""
        from imagenes import sala
        for n in range(62):
            g = P.partida()
            g.pon(P.SALA, n)
            g.llama(N["tapa_las_figuras"])
            g.llama(N["monta_decorado"])
            self.assertEqual(g.lee(0x80C3, 800), bytes(v for f in F.decorado(n) for v in f), n)
            g.llama(N["pinta_cambios"])
            g.llama(N["espera_al_chip"])
            v = np.array([[F.color(g.vram[256 * (y + 6) + x + 8]) for x in range(240)] for y in range(160)], np.uint8)
            self.assertEqual(int((np.asarray(sala(n, gente=False)) != v).any(axis=2).sum()), 0, n)

    def test_las_figuras(self):
        """El dibujo de cada postura, sacado por el juego y por formatos.py."""
        g = P.partida()
        f = P.JUGADOR + 11 * P.LARGO
        for n, r in F.FIG.items():
            for k, x in enumerate(r):
                g.pon(f + 0xF, n, k)
                g.llama(N["busca_dibujo"], ix=f)
                a, b, an, al = F.M[x:x + 4]
                self.assertEqual(g.lee(f + 0x1C, 4), bytes([a, b + 0x14 & 255, an, al]), (n, k))


class Reglas(unittest.TestCase):
    def test_empieza(self):
        g = P.partida()
        self.assertEqual([g.lee(a) for a in (P.SALA, P.VIDAS, P.COMIDA, P.BEBIDA, P.GEMAS)], [6, 7, 60, 60, 0])

    def test_una_vida_menos(self):
        g = P.partida()
        g.llama(N["pierde_vida"])
        self.assertEqual(g.lee(P.VIDAS), 6)

    def test_la_gema_da_una_vida(self):
        g = P.partida()
        g.pon(P.VIDAS, 3)
        c = E.Camara(g)
        E.gema(c)
        self.assertEqual((g.lee(P.GEMAS), g.lee(P.VIDAS)), (1, 4))

    def test_el_idolo_manda_a_la_primera_que_falta(self):
        orden = (8, 16, 23, 38, 57)
        for k in range(6):
            g = P.partida()
            for j in range(k):
                a = g.w(P.MARCAS_GEMAS + 2 * j)
                g.pon(a, g.lee(a) | 0x80)
            g.pon(P.GEMAS, 0)                                 # sin gemas que contar, decide en 256 vueltas
            P.a_sala(g, 28, 1, 11)
            g.hasta(N["entra_sala"])
            self.assertEqual(g.lee(P.SALA), orden[k] if k < 5 else 29)
            for _ in range(40):
                g.hasta(P.VUELTA)
            self.assertEqual(g.lee(P.SALA), orden[k] if k < 5 else 29)    # en el MSX1, la tercera pasaba de largo a la 22

    def test_viveres_y_agua(self):
        """Uno menos cada tres segundos: 60 son tres minutos."""
        g = P.partida()
        a = g.lee(P.COMIDA), g.lee(P.BEBIDA)
        g.pon(0x7DF3, 0)
        for _ in range(9):                                    # nueve avisos de la interrupcion, uno por segundo
            g.pon(0x7DD2, g.lee(0x7DD2) | 0x40)
            g.llama(N["gasta_comida"])
        self.assertEqual((g.lee(P.COMIDA), g.lee(P.BEBIDA)), (a[0] - 3, a[1] - 3))

    def test_teclas(self):
        """O, P, Q y A; STOP para; BS al titulo"""
        for t, bit in (("q", 1), ("a", 2), ("o", 4), ("p", 8), ("arriba", 1), ("abajo", 2), ("izquierda", 4), ("derecha", 8), (" ", 16)):
            g = P.partida()
            g.tecla(t)
            g.llama(N["lee_mando"])
            self.assertEqual(g.lee(0x7DCB), bit, t)
        g = P.partida()
        g.tecla("bs")
        g.hasta(N["a_empezar"])


class Sonido(unittest.TestCase):
    def test_la_musica_vuelve(self):
        cu, v = sonidos.graba("musica")
        self.assertEqual((len(cu), v), (2785, 1))


if __name__ == "__main__":
    unittest.main()
