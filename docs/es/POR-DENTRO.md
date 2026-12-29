# Por dentro

## Las cifras

| | |
|---|---|
| Volcado | sha1 `429605bb0ec6285aaaeecc762c31fe234b9e269b` |
| Bytes en los listados | 33.280 |
| Código | 12.098 bytes |
| Datos, todos con nombre | 21.182 bytes |
| Instrucciones | 5.655, comentadas 4.973: el 87,9 % |
| Y aparte, dibujos | 131.072 bytes |

Con los listados y los dibujos se rehace **el disco entero, byte a byte**.

A mano van los nombres de las rutinas, de las variables y de los datos, y más de quinientos comentarios, casi todos traídos de la versión de MSX1. El resto los escribe un programa nuestro a partir de esos nombres.

## El disco

No tiene ficheros. El ordenador arranca del primer sector, y ese programa (`arranque.asm`) lee dos cosas:

1. **128 KB que van directos a la memoria de video**: la llenan entera.
2. **32 KB con el juego** (`juego.asm`).

De los 360 KB del disco se usan 160.

## La memoria de video

![las losetas](../imagenes/losetas.png)

*Las 256 losetas: 32 columnas de 8. Están justo debajo de la pantalla de carga, donde no se ven.*

Arriba está la pantalla de carga. Debajo, escondidas, **las losetas y todas las figuras**, ya con sus 256 colores. El juego no guarda dibujos: solo sabe **en qué punto está cada uno y cuánto mide**.

## Cómo pinta

Todo lo mueve el chip de video. Cada vez, el juego:

1. mira qué figuras se han movido y **junta las que se tocan** en un rectángulo;
2. en un rincón que no se ve, copia las losetas del fondo y encima las figuras, sin los puntos transparentes;
3. copia ese rectángulo a la pantalla de una vez. Por eso **no parpadea**.

## El resto

Las fichas, los guiones de los enemigos, las salas y el motor de sonido son los de la cinta: están contados en [su web](https://antxiko.github.io/LivingstoneSupongo-disassembly/es/POR-DENTRO.html).

| En `juego.asm` | |
|---|---|
| `una_vuelta` (0x45CA) | la vuelta principal |
| `rut_pertiga` (0x535A) | el salto con pértiga |
| `idolo_28` (0x5A8C) | el ídolo |
| `final` (0x5B2C) | el final |
| `monta_decorado` (0x5BB7) | montar un decorado |
| `truco_opera` (0x6113) | el truco OPERA |
| `loseta_a_la_pantalla` (0x6BFA) | una loseta a la pantalla |
| `copia_figura` (0x6D26) | una figura, con transparencia |
| `pinta_un_grupo` (0x71F8) | juntar las figuras que se tocan |
| `monta_el_grupo` (0x72E4) | montar un trozo de pantalla y copiarlo |

| En `arranque.asm` | |
|---|---|
| `lee_la_memoria_de_video` (0xC082) | llenar la memoria de video |


## Comprobado

- Las 62 salas, contra la pantalla que pinta el juego: **0 puntos distintos**.
- El dibujo de cada postura de los 56 tipos, igual al que saca el juego.
- El truco entero, desde el BASIC, con las dos opciones.
- Los seis casos del ídolo, la gema que da una vida, los víveres, el agua y las teclas.

**Sin comprobar:** no lo hemos jugado de principio a fin, ni en un MSX2 de verdad, ni con joystick. El disco no lleva fecha: el año es el que dan los catálogos.

## Rehacerlo

Pon tu disco en la raíz como `livingstone_msx2.dsk` y ejecuta `make`. Con las tres ROM de un MSX2 (BIOS, SUB-ROM y disco) en la variable `MSX2_ROMS`, separadas por punto y coma, `make imagenes`, `make gif`, `make sonidos` y `make test_juego` rehacen lo demás.
