#!/usr/bin/env python3
"""Los GIF: el juego ejecutado (tools/maquina.py) y las imagenes que pinta el haz, a su ritmo (60 cuadros por segundo).

Para llegar a cada escena se escribe en la memoria la situacion de partida; TOCADO dice que en cada una.
Uso: escenas.py carpeta [escena ...]
"""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import partida as P  # noqa: E402
from partida import VUELTA  # noqa: E402

PAL = [c for g in range(8) for r in range(8) for b in (0, 2, 4, 7) for c in (r * 255 // 7, g * 255 // 7, b * 255 // 7)]     # los 256 colores de SCREEN 8


class Camara:
    def __init__(self, g):
        self.g, self.im, self.t, self.k = g, [], [], 0

    def foto(self):
        a = np.ctypeslib.as_array(self.g.px).reshape(212, 512)[:, ::2]
        i = ((a >> 6 & 7) << 5 | (a >> 3 & 7) << 2 | np.array([0, 1, 1, 1, 2, 2, 3, 3], np.uint16)[a & 7]).astype(np.uint8)
        if not self.im or (i != self.im[-1]).any():
            self.im.append(i)
            self.t.append(self.k)
        self.k += 1

    def cuadros(self, n):
        self.g._ciega.value = 0
        for _ in range(n):
            self.g.corre(1)
            self.foto()
        self.g._ciega.value = 1

    def vueltas(self, n=1):
        """n vueltas del juego, con una imagen por cada cuadro pintado"""
        self.g._ciega.value, self.g.cada = 0, lambda g: self.foto()
        try:
            for _ in range(n):
                self.g.hasta(VUELTA)
        finally:
            self.g._ciega.value, self.g.cada = 1, None

    def guarda(self, ruta, escala=2, cola=1.0):
        t = [round(k * 100 / 60) for k in self.t] + [round(self.k * 100 / 60 + 100 * cola)]
        ims = []
        for i in self.im:
            q = Image.fromarray(i, "P")
            q.putpalette(PAL)
            ims.append(q.resize((256 * escala, 212 * escala), 0))
        ims[0].save(ruta, save_all=True, append_images=ims[1:], duration=[10 * (b - a) for a, b in zip(t, t[1:])], loop=0, disposal=1, optimize=False)
        print("%-26s %5d imagenes %6.1f s %6d KB" % (os.path.basename(ruta), len(ims), t[-1] / 100, os.path.getsize(ruta) // 1024), flush=True)


def _arma(c, n, fuerza, mira=None, luego=60):
    """Elige el arma n, carga el disparo unas vueltas y lo suelta."""
    g = c.g
    g.tecla(str(n))
    c.vueltas(2)
    if mira:
        g.tecla(mira)
        c.vueltas(2)
    g.tecla(" ")
    c.vueltas(fuerza)
    g.tecla()
    c.vueltas(luego)


def _solo(c, *deja):
    """Quita de la sala a todos menos a esos tipos."""
    for f in P.fichas(c.g):
        if f != P.JUGADOR and c.g.lee(f + 0x0F) not in deja:
            c.g.pon(f, c.g.lee(f) | 0x10)
    c.vueltas(2)
    c.im, c.t, c.k = [], [], 0


def _hasta(c, cond, tope=300, cola=20):
    for _ in range(tope):
        c.vueltas()
        if cond():
            break
    else:
        raise AssertionError("no pasa")
    c.vueltas(cola)


def titulo(c):
    c.cuadros(60 * 16)


def paseo(c):
    g = c.g
    for t, n in ((("derecha",), 14), ((), 3), (("izquierda",), 8), ((), 2), (("arriba",), 2), ((), 14), (("abajo",), 5), ((), 3), (("derecha",), 10), (("derecha", "arriba"), 2), ((), 16)):
        g.tecla(*t)
        c.vueltas(n)


def bumeran(c):
    P.a_sala(c.g, 26, 12, 14)
    _solo(c)
    _arma(c, 1, 8, None, 80)


def cuchillo(c):
    P.a_sala(c.g, 26, 12, 14)
    _solo(c, 9)
    _arma(c, 2, 14, None, 40)


def granada(c):
    P.a_sala(c.g, 26, 12, 14)
    _solo(c)
    _arma(c, 3, 9, None, 60)


def pertiga(c):
    P.a_sala(c.g, 26, 12, 14)
    _solo(c)
    _arma(c, 4, 26, None, 60)


def planta(c):
    P.a_sala(c.g, 4, 6, 14)
    _solo(c, 9)
    v = c.g.lee(P.VIDAS)
    c.g.tecla("derecha")
    _hasta(c, lambda: c.g.lee(P.VIDAS) < v, 260)


def pajaro(c):
    """El pajaro sale al azar: se crea ya, con la rutina del juego, junto al jugador."""
    g = c.g
    P.a_sala(g, 26, 12, 14)
    c.vueltas(4)
    for _ in range(4000):
        if P.fichas(g, 7):
            break
        g.hasta(VUELTA)
    f = P.fichas(g, 7)
    assert f, "no sale"
    P.pon(g, f[0], 6, 10)
    for _ in range(400):
        c.vueltas()
        f = P.fichas(g, 7)
        if g.lee(P.SALA) == 57:
            break
        if f and not g.lee(P.ESTADO) & 0x80:
            j = P.JUGADOR
            x, y = g.lee(f[0] + 0x0C), g.lee(f[0] + 0x0E)
            P.pon(g, f[0], x + (g.lee(j + 0x0C) > x) - (g.lee(j + 0x0C) < x), y + (g.lee(j + 0x0E) > y) - (g.lee(j + 0x0E) < y))
    assert g.lee(P.SALA) == 57, "no llega al nido"
    c.vueltas(80)


def trampilla(c):
    P.a_sala(c.g, 5, 8, 14)
    c.g.tecla("derecha")
    _hasta(c, lambda: c.g.lee(P.SALA) in (55, 58), 60, 0)
    c.g.tecla()
    c.vueltas(50)


def plataforma(c):
    P.a_sala(c.g, 0, 21, 12)
    _solo(c)
    c.vueltas(110)


def vagoneta(c):
    P.a_sala(c.g, 14, 4, 14)
    _hasta(c, lambda: bool(P.fichas(c.g, 24)), 900, 70)


def tornado(c):
    P.a_sala(c.g, 39, 6, 5)
    c.vueltas(3)
    c.g.llama(0x5A0A, bc=0x0418)
    c.vueltas(90)


def lanzas(c):
    P.a_sala(c.g, 30, 4, 14)
    c.g.tecla("derecha")
    c.vueltas(70)


def gema(c):
    """Cae sobre la gema desde lo alto de la cueva."""
    P.a_sala(c.g, 16, 9, 3, -1)
    _solo(c, 40)
    P.pon(c.g, P.JUGADOR, 6, 1)
    _hasta(c, lambda: c.g.lee(P.GEMAS) > 0, 60, 25)


def idolo_falta(c):
    P.a_sala(c.g, 27, 35, 11)
    c.g.tecla("derecha")
    _hasta(c, lambda: c.g.lee(P.SALA) == 28, 60, 0)
    c.g.tecla()
    _hasta(c, lambda: c.g.lee(P.SALA) != 28, 900, 20)


def idolo_abre(c):
    g = c.g
    g.pon(P.GEMAS, 5)
    for k in range(5):
        g.pon(g.w(P.MARCAS_GEMAS + 2 * k), g.lee(g.w(P.MARCAS_GEMAS + 2 * k)) | 0x80)
    P.a_sala(g, 27, 35, 11)
    g.tecla("derecha")
    _hasta(c, lambda: g.lee(P.SALA) == 28, 60, 0)
    g.tecla()
    _hasta(c, lambda: g.lee(P.SALA) == 29, 1200, 25)


def fuego(c):
    P.a_sala(c.g, 35, 9, 8)
    _solo(c)
    v = c.g.lee(P.VIDAS)
    c.g.tecla("derecha")
    _hasta(c, lambda: c.g.lee(P.VIDAS) < v, 200, 20)


def agua(c):
    P.a_sala(c.g, 0, 8, 6)
    _solo(c)
    v = c.g.lee(P.VIDAS)
    c.g.tecla("derecha")
    _hasta(c, lambda: c.g.lee(P.VIDAS) < v, 200, 20)


def poblado(c):
    P.a_sala(c.g, 22, 15, 14)
    c.vueltas(90)


def sirenas(c):
    P.a_sala(c.g, 40, 14, 5)
    c.vueltas(80)


def templo(c):
    P.a_sala(c.g, 33, 4, 14)
    c.vueltas(80)


def cuevas(c):
    P.a_sala(c.g, 44, 12, 3)
    c.vueltas(80)


def final(c):
    P.a_sala(c.g, 60, 2, 13)
    c.g.pon(P.GRABA, 1)
    c.g.llama(P.N["limpia_y_monta"])
    n = 0
    for _ in range(60 * 45):
        c.cuadros(1)
        if c.g.lee(P.SALA) == 61:
            n += 1
            if n > 100:
                break


NADA = "nada"
SITIO = "la sala y el sitio del jugador"
SOLO = SITIO + ", y se ha quitado a quien estorbaba"
ESCENAS = {
    "titulo": (P.titulo, titulo, NADA),
    "paseo": (P.partida, paseo, NADA),
    "bumeran": (P.partida, bumeran, SOLO), "cuchillo": (P.partida, cuchillo, SOLO), "granada": (P.partida, granada, SOLO), "pertiga": (P.partida, pertiga, SOLO),
    "planta": (P.partida, planta, SOLO), "pajaro": (P.partida, pajaro, SITIO + ", y el del pajaro"), "trampilla": (P.partida, trampilla, SITIO),
    "plataforma": (P.partida, plataforma, SOLO), "vagoneta": (P.partida, vagoneta, SITIO), "tornado": (P.partida, tornado, SITIO + "; el tornado se ha llamado con su rutina"), "lanzas": (P.partida, lanzas, SITIO),
    "gema": (P.partida, gema, SOLO), "idolo_falta": (P.partida, idolo_falta, SITIO), "idolo_abre": (P.partida, idolo_abre, SITIO + ", y las cinco gemas"),
    "fuego": (P.partida, fuego, SOLO), "agua": (P.partida, agua, SOLO), "poblado": (P.partida, poblado, SITIO),
    "sirenas": (P.partida, sirenas, SITIO), "templo": (P.partida, templo, SITIO), "cuevas": (P.partida, cuevas, SITIO), "final": (P.partida, final, SITIO),
}
TOCADO = {k: v[2] for k, v in ESCENAS.items()}


def truco(d):
    """Las ordenes en el BASIC, y un paseo por la sala 24 con los enemigos parados"""
    im = os.path.join(os.path.dirname(d.rstrip("/")), "imagenes")
    os.makedirs(im, exist_ok=True)
    P.con_el_truco().resize((512, 424), 0).save(os.path.join(im, "truco_basic.png"), optimize=True)
    g = P.partida()
    P.a_sala(g, 24, 3, 14)
    c = Camara(g)
    c.vueltas(6)
    c.im, c.t, c.k = [], [], 0
    g.tecla("derecha")
    c.vueltas(62)
    c.guarda(os.path.join(d, "truco.gif"))
    P.BASE.clear()


def main(d, cuales):
    os.makedirs(d, exist_ok=True)
    if not cuales or "truco" in cuales:
        truco(d)
        cuales = [n for n in cuales if n != "truco"]
        if not cuales and len(sys.argv) > 2:
            return
    for n in cuales or ESCENAS:
        monta, juega, _t = ESCENAS[n]
        c = Camara(monta())
        try:
            juega(c)
        except (AssertionError, RuntimeError, StopIteration) as e:
            print("MAL", n, repr(e))
        if c.im:
            c.guarda(os.path.join(d, n + ".gif"))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
