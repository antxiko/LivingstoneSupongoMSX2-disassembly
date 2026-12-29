# Secretos y fallos

## El truco: vidas sin fin y enemigos parados

Al empezar, el juego mira si en un rincón de la memoria pone **OPERA**. Si lo pone, no te quita vidas, y puede dejar **paradas a 17 clases de enemigos**.

**Primero**, enciende el ordenador **sin el disco** y espera a que salga el BASIC.

**Después**, escribe estas tres líneas, con RETURN al final de cada una:

```
FORI=0TO25:POKE&HD000+I,32:NEXT
FORI=1TO5:POKE&HCFFF+I,ASC(MID$("OPERA",I)):NEXT
POKE&HD005,19
```

**Por último**, mete el disco y escribe `DEFUSR=0:A=USR(0)`. El ordenador se reinicia y carga el juego.

![las tres líneas](../imagenes/truco_basic.png)

![los enemigos, parados](../imagenes/truco.gif)

*Con el truco puesto. Los guerreros siguen ahí, pero ni se mueven ni hacen nada. La sala se ha elegido escribiendo en la memoria.*

Si solo quieres las vidas, en la tercera línea pon un **2** en vez de un 19.

Se paran el pájaro, las plantas, los ojos, los monos, los guerreros, las vagonetas, las rocas, los murciélagos, los brujos, las sirenas, los tornados, las lanzas y las bolas de fuego. Los demás siguen igual, y también el agua, el fuego y el hambre: te matan, pero no pierdes la vida.

*Lo hemos hecho así, paso a paso, en nuestro emulador, con las ROM de un MSX2 japonés. En otros modelos la memoria puede estar repartida de otra manera.*

La cinta de MSX1 tiene [otro truco con la misma palabra](https://antxiko.github.io/LivingstoneSupongo-disassembly/es/SECRETOS-Y-FALLOS.html), pero se escribe de otra forma y solo da vidas.

## La versión inglesa que hay dentro

![los letreros en inglés](../imagenes/ingles.png)

Entre los dibujos del disco están **LIVINGSTONE I PRESUME**, **TO BE CONTINUED** y **I PRESUME**, el del título. Ninguna parte del juego los usa: siempre salen los españoles.

## Livingstone dice que no

![el que espera](../imagenes/fig_livingstone.png) ![las respuestas](../imagenes/fig_respuesta.png)

Al «Livingstone, supongo», el hombre del trono contesta **«NO»**. Sale entonces «CONTINUARÁ», y él responde «OK».

## El ídolo, arreglado

En la cinta, si la primera gema que faltaba era la tercera, el ídolo te mandaba a la sala 23 y acababas en la 22. Aquí **te quedas en la 23**. Hemos comprobado los seis casos.

## Se frena solo

Con menos de 11 personajes y objetos en pantalla, el juego **pierde el tiempo a propósito** (0x4B2F). Así va parecido con la sala vacía y con la sala llena.

## Restos

- Una rutina para escribir letras del revés, otra que crea fichas desde una lista, y varias más que nadie llama.
- Detrás del arranque del disco hay un trozo de MSX-DOS, del ordenador donde lo hicieron.

## Las copias

Hay otras dos copias del disco. El juego es el mismo en las tres. Solo cambian **cuatro líneas del cielo** de la pantalla de carga y, en una, un rincón de la memoria de video que no se ve y se borra al jugar.
