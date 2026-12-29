# Livingstone Supongo (MSX2) - desensamblado comentado

*(Also [in English](README.md).)*

El desensamblado comentado de **Livingstone Supongo (MSX2)** (Opera Soft, 1986) para MSX, un disquete que arranca solo.

- **100 %** del binario explicado: 12.098 bytes de código y 21.182 de datos con nombre; ni un byte sin asignar.
- **87,9 %** de las instrucciones comentadas, 705 rutinas y etiquetas.
- El listado reensambla en el volcado **byte a byte** (`make verify`).
- Un truco escondido, con todos los pasos: **vidas sin fin y 17 clases de enemigos paradas**: [SECRETOS Y FALLOS](docs/es/SECRETOS-Y-FALLOS.md).
- Las 61 salas en un mapa, a 256 colores: [EL MAPA](docs/es/EL-MAPA.md).
- Qué cambia frente a la cinta de MSX1: [LAS DOS VERSIONES](docs/es/LAS-DOS-VERSIONES.md).
- Cada imagen y cada sonido sale de leer el disco o de ejecutarlo en nuestro propio emulador.

La web: <https://antxiko.github.io/LivingstoneSupongoMSX2-disassembly/es/>
(en inglés: <https://antxiko.github.io/LivingstoneSupongoMSX2-disassembly/>).

## Rehacerlo

La imagen del original no se distribuye. Pon la tuya en la raíz como `livingstone_msx2.dsk` (sha1 `429605bb...`) y ejecuta `make`. Los detalles están en [POR DENTRO](docs/es/POR-DENTRO.md).

## Legal

El juego es de sus titulares. La licencia de `LICENSE` cubre solo las herramientas, los comentarios, el análisis y la documentación. Lee [AVISO-LEGAL.md](AVISO-LEGAL.md).
