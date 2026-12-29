#!/usr/bin/env python3
"""Las imagenes de la web, dibujadas desde los datos del disco (tools/formatos.py): la pantalla de carga, el mapa, las 62 salas, los personajes y lo que
no se usa. Uso: imagenes.py carpeta
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import formatos as F  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

BLANCO, CELESTE, FONDO = (255, 255, 255), (255, 255, 150), (70, 70, 110)
NOMBRE = {0: "explorador", 1: "bumeran", 2: "cuchillo", 3: "granada", 4: "pertiga", 5: "numeros", 6: "explosion", 7: "pajaro", 8: "gotas", 9: "planta", 10: "interruptor",
          11: "ojos", 12: "mono", 13: "criado", 14: "guerrero", 15: "guerrero_torre", 16: "guerrero_cabana", 17: "tinaja", 18: "gota_lava", 19: "dardo", 20: "hueso", 21: "flecha",
          22: "lanza_curva", 23: "nube", 24: "vagoneta", 25: "roca", 26: "escorpion", 27: "lagarto", 28: "murcielago", 29: "brujo", 30: "sirena", 31: "maza",
          32: "corazon", 33: "tornado", 34: "lanzas", 35: "idolo", 37: "livingstone", 38: "guardian", 39: "bola_fuego", 40: "gema", 41: "viveres", 42: "agua", 43: "serpiente",
          44: "arana", 45: "indigena", 46: "tiro", 47: "pez", 48: "pirana", 49: "cocodrilo", 50: "tambor", 52: "opera_soft", 53: "supongo", 54: "bocadillos", 55: "respuesta"}


def pinta_figura(im, d, x, y):
    an, al, g = F.dibujo(d)
    for r in range(al):
        for c in range(an):
            if g[r][c] and 0 <= x + c < im.width and 0 <= y + r < im.height:
                im.putpixel((x + c, y + r), F.color(g[r][c]))
    return an, al


def sala(n, gente=True):
    m = F.decorado(n)
    im = Image.new("RGB", (6 * F.COLUMNAS, 8 * F.FILAS))
    px = im.load()
    for f in range(F.FILAS):
        for c in range(F.COLUMNAS):
            for y, lin in enumerate(F.loseta(m[f][c])):
                for x, v in enumerate(lin):
                    px[6 * c + x, 8 * f + y] = F.color(v)
    if gente:
        for g in F.sala(n)[1]:
            v = F.FIG[g[1]]
            pinta_figura(im, v[min(g[2], len(v) - 1)], (g[4] * 256 + g[3]) * 6 // 256, (g[6] * 256 + g[5]) // 32)
    return im


def salidas(n):
    """{lado: sala}. Las de los lados valen por encima (alto) o por debajo de la fila 9; con el bit 6, la de abajo es por el suelo."""
    a, b, c, d = F.sala(n)[0]
    r = {}
    for k, v in (("izq", a), ("izq_alto", b), ("der_alto", c), ("der", d)):
        if v < 0xFE:
            r["abajo" if k == "der" and v & 0x40 else k] = v & 0x3F
    return r


CAE = {5: (55, 58), 6: (55, 58), 17: (55, 58), 21: (55, 58), 43: (44,), 52: (53,)}
FILAS_MAPA = ([24, 23, 22, 21, 20, 19, 18, 16], [15, 14, 13, 12, 11, 10, 9, 8], [7, 1, 2, 3, 6, 5, 4, 17], [0, 57, 55, 58, 53], [37, 38, 39, 40, 41, 42, 25, 26],
              [27, 28, 29, 30, 31, 32, 33, 34], [35, 36, 43], [44, 45, 49], [46], [50, 47], [48, 51, 52, 54, 56, 59, 60])


def mapa(idioma="es"):
    t = {"es": dict(izq="izq.", izq_alto="izq. arriba", der="der.", der_alto="der. arriba", abajo="abajo", cae="cae a"),
         "en": dict(izq="left", izq_alto="upper left", der="right", der_alto="upper right", abajo="down", cae="falls to")}[idioma]
    W, H = 248, 206
    im = Image.new("RGB", (8 * W + 8, len(FILAS_MAPA) * H + 8), (24, 24, 32))
    d, gr, pe = ImageDraw.Draw(im), ImageFont.load_default(size=20), ImageFont.load_default(size=15)
    assert sorted(x for f in FILAS_MAPA for x in f) == list(range(61))
    for j, f in enumerate(FILAS_MAPA):
        for i, n in enumerate(f):
            x, y = 8 + i * W, 8 + j * H
            im.paste(sala(n), (x, y))
            d.text((x, y + 162), str(n), BLANCO, font=gr)
            ve = {f[i - 1] if i else None, f[i + 1] if i + 1 < len(f) else None}
            r = []
            for k, v in salidas(n).items():
                if v not in ve and (t[k.replace("_alto", "")], v) not in r:
                    r.append((t[k], v))
            por = {}
            for k, v in r:
                por.setdefault(v, []).append(k)
            s = ["%s %d" % (min(k, key=len), v) for v, k in por.items()]
            if n in CAE:
                s.append("%s %s" % (t["cae"], "/".join(map(str, CAE[n]))))
            for k in range(0, len(s), 2):
                d.text((x + 34, y + 162 + 9 * k), "   ".join(s[k:k + 2]), CELESTE, font=pe)
    return im


def tira(n, s=3):
    v = [d for d in dict.fromkeys(F.FIG[n]) if n or F.M[d + 1] < 200]      # la ultima del explorador no apunta a un dibujo
    an, al = max(F.dibujo(d)[0] for d in v), max(F.dibujo(d)[1] for d in v)
    por = max(1, min(len(v), 900 // ((an + 4) * s)))
    im = Image.new("RGB", ((an + 4) * por, (al + 4) * -(-len(v) // por)), FONDO)
    for i, d in enumerate(v):
        pinta_figura(im, d, (an + 4) * (i % por) + 2, (al + 4) * (i // por) + 2)
    return im.resize((im.width * s, im.height * s), 0)


def trozo(x, y, an, al, s=4, transparente=False):
    """Un rectangulo de la memoria de video, tal cual"""
    im = Image.new("RGB", (an, al), FONDO)
    for j in range(al):
        for i in range(an):
            v = F.V[256 * (y + j) + x + i]
            if v or not transparente:
                im.putpixel((i, j), F.color(v))
    return im.resize((an * s, al * s), 0)


def ingles():
    """Los tres letreros en ingles, que ninguna postura usa"""
    v = [trozo(x, 276 + y, an, al, 4, True) for x, y, an, al in ((143, 201, 42, 20), (185, 197, 37, 20), (185, 217, 50, 11))]
    im = Image.new("RGB", (sum(i.width for i in v) + 64, max(i.height for i in v) + 32), FONDO)
    x = 16
    for i in v:
        im.paste(i, (x, 16))
        x += i.width + 16
    return im


def main(c):
    os.makedirs(c, exist_ok=True)

    def g(n, im):
        im.quantize(256, dither=Image.Dither.NONE).save(os.path.join(c, n + ".png"), optimize=True)
    g("pantalla_carga", trozo(0, 0, 256, 212, 2))
    g("losetas", trozo(0, 212, 192, 64, 4))
    g("ingles", ingles())
    for n in range(62):
        g("sala_%02d" % n, sala(n))
    for suf, i in (("", "es"), ("_en", "en")):
        m = mapa(i)
        g("mapa" + suf, m)
        g("mapa%s_peq" % suf, m.resize((m.width // 2, m.height // 2), Image.LANCZOS))
    for n, x in NOMBRE.items():
        g("fig_" + x, tira(n))


if __name__ == "__main__":
    main(sys.argv[1])
