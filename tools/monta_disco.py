#!/usr/bin/env python3
"""El disco, en las dos direcciones.

  prepara   de la imagen a los trozos, cada uno donde se ejecuta:
              arranque.raw  0xC000-0xC1FF: el sector 0; lee lo demas
              video.raw     los sectores 1 a 256: los 128 KB de la memoria de video, 512 lineas de 256 puntos
              juego.raw     0x0100-0x80FF: el juego, de los sectores 257 a 320
              resto.raw     del sector 321 al final: disco sin usar
  monta     de lo ensamblado (work/monta/*.bin) al disco entero, y mira que su sha256 es el del original
"""
import hashlib
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(RAIZ, "work")
DISCO = os.path.join(RAIZ, "livingstone_msx2.dsk")
SHA = "043de8f0c37058b0249ac54c475aa384095b6ae23ee28d580613f2848506b3e4"
TROZOS = (("arranque", 0, 1), ("video", 1, 257), ("juego", 257, 321), ("resto", 321, 720))


def lee(*r):
    with open(os.path.join(*r), "rb") as f:
        return f.read()


def prepara():
    d = lee(DISCO)
    assert hashlib.sha256(d).hexdigest() == SHA
    for n, a, b in TROZOS:
        with open(os.path.join(W, n + ".raw"), "wb") as f:
            f.write(d[512 * a:512 * b])


def monta(d):
    return lee(d, "arranque.bin") + lee(W, "video.raw") + lee(d, "juego.bin") + bytes([0xE5]) * (512 * 399)


def main():
    if sys.argv[1] == "prepara":
        prepara()
        return 0
    t = monta(sys.argv[2])
    h = hashlib.sha256(t).hexdigest()
    print("  disco: %d bytes  %s  %s" % (len(t), h, "IDENTICO al original" if h == SHA else "DISTINTO"))
    return h != SHA


if __name__ == "__main__":
    sys.exit(main())
