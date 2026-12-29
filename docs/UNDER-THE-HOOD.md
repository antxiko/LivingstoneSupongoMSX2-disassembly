# Under the hood

## The numbers

| | |
|---|---|
| Dump | sha1 `429605bb0ec6285aaaeecc762c31fe234b9e269b` |
| Bytes in the listings | 33,280 |
| Code | 12,098 bytes |
| Data, all of it named | 21,182 bytes |
| Instructions | 5,655, 4,973 of them commented: 87.9% |
| And, on top of that, drawings | 131,072 bytes |

The listings and the drawings give back **the whole disk, byte for byte**.

The names of the routines, of the variables and of the data are written by hand, and so are over five hundred comments, almost all brought from the MSX1 version. The rest are written by a program of ours from those names. The comments are in Spanish.

## The disk

It has no files. The computer starts from the first sector, and that program (`arranque.asm`) reads two things:

1. **128 KB that go straight into video memory**: they fill it completely.
2. **32 KB with the game** (`juego.asm`).

Of the disk's 360 KB, 160 are used.

## The video memory

![the tiles](imagenes/losetas.png)

*The 256 tiles: 32 columns of 8. They sit right below the loading screen, where they cannot be seen.*

At the top is the loading screen. Below it, hidden, **the tiles and every figure**, already in their 256 colours. The game keeps no drawings: it only knows **where each one is and how big it is**.

## How it draws

The video chip moves everything. Each time, the game:

1. looks at which figures have moved and **groups the ones that touch** into a rectangle;
2. in a corner that cannot be seen, copies the background tiles and then the figures on top, leaving out the see-through dots;
3. copies that rectangle to the screen in one go. That is why **it does not flicker**.

## The rest

The characters, the enemies' scripts, the rooms and the sound engine are the ones from the tape: they are explained on [its site](https://antxiko.github.io/LivingstoneSupongo-disassembly/UNDER-THE-HOOD.html).

| In `juego.asm` | |
|---|---|
| `una_vuelta` (0x45CA) | the main loop |
| `rut_pertiga` (0x535A) | the pole vault |
| `idolo_28` (0x5A8C) | the idol |
| `final` (0x5B2C) | the ending |
| `monta_decorado` (0x5BB7) | building a room |
| `truco_opera` (0x6113) | the OPERA cheat |
| `loseta_a_la_pantalla` (0x6BFA) | a tile to the screen |
| `copia_figura` (0x6D26) | a figure, with see-through dots |
| `pinta_un_grupo` (0x71F8) | grouping the figures that touch |
| `monta_el_grupo` (0x72E4) | building a piece of screen and copying it |

| In `arranque.asm` | |
|---|---|
| `lee_la_memoria_de_video` (0xC082) | filling the video memory |


## Checked

- All 62 rooms, against the screen the game draws: **0 dots different**.
- The drawing for every pose of the 56 kinds, the same as the game picks.
- The whole cheat, from BASIC, with both options.
- The idol's six cases, the gem that gives a life, food, water and the keys.

**Not checked:** we have not played it from start to finish, nor on a real MSX2, nor with a joystick. The disk carries no date: the year is the one given in catalogues.

## Rebuild it

Put your disk in the root as `livingstone_msx2.dsk` and run `make`. With the three ROMs of an MSX2 (BIOS, SUB-ROM and disk) in the `MSX2_ROMS` variable, separated by semicolons, `make imagenes`, `make gif`, `make sonidos` and `make test_juego` rebuild the rest.
