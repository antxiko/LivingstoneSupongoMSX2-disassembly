#!/usr/bin/env python3
"""Las figuras, los decorados y las salas, leidos de los datos del disco (work/juego.raw y work/video.raw) igual que los lee el codigo."""
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _lee(n):
    with open(os.path.join(RAIZ, "work", n + ".raw"), "rb") as f:
        return f.read()


M, V = bytes(0x100) + _lee("juego"), _lee("video")            # la memoria del juego, y la de video: 512 lineas de 256 puntos
FIGURAS, POSTURAS, DIBUJOS, DECORADOS, TABLA_DECORADOS, PIEZAS = 0x3234, 0x32A4, 0x347A, 0x0103, 0x1BC3, 0x1C41
SALAS, TIPOS, LETRA = 0x3974, 0x3904, 0x2064
COLUMNAS, FILAS = 40, 20
AZUL = (0, 2, 4, 7)


def w(a):
    return M[a] | M[a + 1] << 8


def color(v):
    """Un punto de SCREEN 8: tres bits de verde, tres de rojo y dos de azul"""
    return (v >> 2 & 7) * 255 // 7, (v >> 5) * 255 // 7, AZUL[v & 3] * 255 // 7


def _figuras():
    """{tipo: [direccion de los cuatro datos de cada postura]}. Cada lista acaba donde empieza otra."""
    ini = [w(FIGURAS + 2 * n) for n in range(56)]
    out = {}
    for n, p in enumerate(ini):
        fin = min([x for x in ini if x > p] + [DIBUJOS])
        out[n] = [w(a) for a in range(p, fin, 2)]
    return out


FIG = _figuras()


def dibujo(d):
    """(ancho, alto, [lineas de puntos; 0 es transparente])"""
    x, y, an, al = M[d:d + 4]
    y += 0x114                                                # 276: detras de la pantalla de carga y de las losetas
    return an, al, [V[256 * (y + j) + x:256 * (y + j) + x + an] for j in range(al)]


def loseta(n):
    """Ocho lineas de seis puntos: ocho filas de losetas desde la linea 212"""
    x, y = (n >> 3) * 6, 212 + 8 * (n & 7)
    return [V[256 * (y + j) + x:256 * (y + j) + x + 6] for j in range(8)]


def letra(c):
    a = LETRA + 48 * c
    return [M[a + 6 * j:a + 6 * j + 6] for j in range(8)]


def decorado(n):
    """El mapa de losetas de un decorado, como lo monta 0x5BB7."""
    m = [[0] * COLUMNAS for _ in range(FILAS)]
    p = DECORADOS + w(TABLA_DECORADOS + 2 * n)
    for k in range(M[p]):
        x, y, z = M[p + 1 + 4 * k], M[p + 2 + 4 * k], PIEZAS + w(p + 3 + 4 * k)
        an, al = M[z], M[z + 1]
        for j in range(al):
            for i in range(an):
                v, q = M[z + 2 + j * an + i], (y + j) * COLUMNAS + x + i
                if v and q < FILAS * COLUMNAS:
                    m[q // COLUMNAS][q % COLUMNAS] = v
    return m


def sala(n):
    """([cuatro salidas], [los nueve bytes de cada personaje], [rutinas propias])"""
    p = w(SALAS + 2 * n)
    sal, q = list(M[p:p + 4]), p + 5
    gente = [bytes(M[q + 9 * k:q + 9 * k + 9]) for k in range(M[p + 4])]
    q += 9 * len(gente)
    return sal, gente, [w(q + 1 + 2 * k) for k in range(M[q])]
