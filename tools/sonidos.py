#!/usr/bin/env python3
"""La musica y los nueve efectos: se ejecuta el motor de sonido del juego (la rutina "toca") una vez por interrupcion, a 60 Hz, se apunta lo que escribe
en el PSG y se sintetiza. La musica es una vuelta entera: hasta que el estado de los tres canales se repite, o hasta que acaba.

Uso: sonidos.py carpeta
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import partida as P  # noqa: E402

HZ = 60
# fichero: su partitura; la musica son tres, y la pide su rutina
SONIDOS = {"musica": None, "lanza_bumeran": 0x74A7, "salto": 0x74B8, "explosion_son": 0x74C9, "puntos_son": 0x74DD, "disparo_enemigo": 0x74EE, "salto_corto": 0x74FF, "lanza_cuchillo": 0x7510,
           "tiro_escondido": 0x7521, "coge_objeto": 0x7535}
CANALES, FIN = 0x8056, 0x80C2


def graba(nombre, tope=60 * 400):
    """([escrituras de cada interrupcion], por cual vuelve a empezar o None)"""
    g, N = P.partida(), P.N
    g.llama(N["calla"])
    for _ in range(5):
        g.llama(N["toca"])
    if nombre == "musica":
        g.llama(N["musica_presentacion"])
    else:
        g.llama(N["pon_efecto"], hl=SONIDOS[nombre])
    g.z.iff = 0
    g.sonidos()
    out, vistos = [], {}
    for k in range(tope):
        e = g.lee(CANALES, FIN - CANALES)
        if e in vistos and nombre == "musica":
            return out, vistos[e]
        vistos[e] = k
        g.z.iff = 0
        g.llama(N["toca"])
        out.append([(r, v) for _t, r, v in g.sonidos() if r < 14])
        if not any(g.lee(CANALES + 25 * c) & 0x80 for c in range(3)):
            return out, None
    raise RuntimeError("no acaba: " + nombre)


def main(d):
    import numpy as np
    from psg_sintesis import MUESTREO, a_mp3, desarrolla, sintetiza
    os.makedirs(d, exist_ok=True)
    for n in SONIDOS:
        cu, v = graba(n)
        todo, fundido = desarrolla(cu, v, hz=HZ, fundido=4.0)
        w = sintetiza(todo, hz=HZ, psg0={7: 0xB8})
        if len(w) < MUESTREO:
            w = np.concatenate([w, np.zeros(MUESTREO - len(w), np.int16)])
        a_mp3(w, os.path.join(d, n + ".mp3"), fundido, hz=HZ)
        print("%-16s %6.2f s, vuelve a %s, %d bytes" % (n, len(cu) / HZ, v, os.path.getsize(os.path.join(d, n + ".mp3"))))


if __name__ == "__main__":
    main(sys.argv[1])
