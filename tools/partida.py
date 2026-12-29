#!/usr/bin/env python3
"""Lo que hace falta para llevar la partida a una escena: variables, fichas y salas (los nombres, en src/variables_juego.txt)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from maquina import Maquina  # noqa: E402

VIDAS, SALA, COMIDA, BEBIDA, GEMAS, ESTADO, PUNTOS, GRABA = 0x7DD3, 0x7DD5, 0x7DDE, 0x7DDF, 0x7DE2, 0x7DE5, 0x7E43, 0x7DCF
JUGADOR, LARGO, MARCAS_GEMAS = 0x7E59, 0x26, 0x3808
BASE = {}


def nombres():
    """{nombre: direccion} de las rutinas de src/juego.mano"""
    with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "juego.mano"), encoding="utf-8") as f:
        return {p[2]: int(p[1], 16) for p in (x.rstrip("\n").split(" ", 3) for x in f) if p[0] == "L"}


N = nombres()
VUELTA, TITULO = N["una_vuelta"], N["espera_titulo"]


def _base(n, f):
    if n not in BASE:
        BASE[n] = f().guarda()
    g = BASE["g"]
    g.repon(BASE[n])
    g.tecla()
    g.sonidos()
    return g


def recien_cargado():
    """A punto de entrar en el juego, con la imagen todavia en la pantalla. Solo hay una maquina a la vez."""
    def f():
        g = BASE["g"] = BASE.get("g") or Maquina()
        g.hasta(0x0100, tope=60000)
        return g
    return _base("cargado", f)


def titulo():
    """El juego recien arrancado, en el titulo."""
    def f():
        g = recien_cargado()
        g.hasta(TITULO)
        return g
    return _base("titulo", f)


def partida():
    """El principio de la partida, en la sala 6."""
    def f():
        g = titulo()
        g.tecla(" ")
        while g.lee(SALA) == 61:
            g.corre(1)
        g.tecla()
        for _ in range(3):
            g.hasta(VUELTA)
        return g
    return _base("partida", f)


def fichas(g, tipo=None):
    r = [JUGADOR + LARGO * k for k in range(12) if g.lee(JUGADOR + LARGO * k) & 0x80]
    return [f for f in r if tipo is None or g.lee(f + 0x0F) == tipo]


def pon(g, f, x=None, y=None):
    if x is not None:
        g.pon(f + 0x0B, 0, x)
        g.pon(f + 3, 0, x)
    if y is not None:
        g.pon(f + 0x0D, 0, y)
        g.pon(f + 5, 0, y)


def a_sala(g, n, x, y, mira=1):
    """Pone al jugador en X, Y y monta la sala n con las rutinas del juego."""
    g.llama(N["tapa_las_figuras"])                            # las de la sala de antes
    g.pon(SALA, n)
    j = JUGADOR
    pon(g, j, x, y)
    g.pon(j, 0xC0)
    for k in (0x24, 0x11, 2):
        g.pon(j + k, 0)
    g.pon(j + 0x13, mira & 255)
    g.pon(ESTADO, 0)
    for r, ix in (("quita_plataforma", None), ("fija_sitio", j), ("guarda_entrada", None), ("limpia_y_monta", None)):
        g.llama(N[r], ix=ix)


def escribe_en_basic(g, *lineas):
    """Mete cada linea en la cola del teclado, a trozos, como si se escribiera"""
    for t in lineas:
        t += "\r"
        while t:
            q, t = t[:30].encode(), t[30:]
            g.pon(0xFBF0, *q)
            g.ponw(0xF3FA, 0xFBF0)
            g.ponw(0xF3F8, 0xFBF0 + len(q))
            while g.w(0xF3FA) != g.w(0xF3F8):
                g.corre(1)
        g.corre(120)


TRUCO = ('FORI=0TO25:POKE&HD000+I,32:NEXT', 'FORI=1TO5:POKE&HCFFF+I,ASC(MID$("OPERA",I)):NEXT', "POKE&HD005,19", "DEFUSR=0:A=USR(0)")


def con_el_truco():
    """Encendido sin disco, las tres ordenes, el disco dentro y reiniciar. Deja a punto lo demas de este modulo."""
    g = Maquina()
    BASE.clear()
    BASE["g"] = g
    g.fuera.value = 1
    g.corre(900)
    escribe_en_basic(g, *TRUCO[:3])
    antes = g.foto()
    g.fuera.value = 0
    escribe_en_basic(g, TRUCO[3])
    g.hasta(0x0100, tope=60000)
    BASE["cargado"] = g.guarda()
    return antes
