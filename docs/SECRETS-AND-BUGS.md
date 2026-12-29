# Secrets and bugs

## The cheat: endless lives and frozen enemies

When it starts, the game checks whether a corner of memory says **OPERA**. If it does, you lose no lives, and it can leave **17 kinds of enemies frozen**.

**First**, switch the computer on **without the disk** and wait for BASIC.

**Then** type these three lines, with RETURN after each one:

```
FORI=0TO25:POKE&HD000+I,32:NEXT
FORI=1TO5:POKE&HCFFF+I,ASC(MID$("OPERA",I)):NEXT
POKE&HD005,19
```

**Finally**, put the disk in and type `DEFUSR=0:A=USR(0)`. The computer restarts and loads the game.

![the three lines](imagenes/truco_basic.png)

![the enemies, frozen](imagenes/truco.gif)

*With the cheat on. The warriors are still there, but they neither move nor do anything. The room was chosen by writing in memory.*

If you only want the lives, put a **2** instead of 19 in the third line.

It freezes the bird, the plants, the eyes, the monkeys, the warriors, the mine carts, the rocks, the bats, the witch doctors, the mermaids, the whirlwinds, the spears and the fireballs. The rest carry on as usual, and so do water, fire and hunger: they kill you, but you do not lose the life.

*We did it exactly like this, step by step, on our emulator, with the ROMs of a Japanese MSX2. On other models the memory may be laid out differently.*

The MSX1 tape has [another cheat with the same word](https://antxiko.github.io/LivingstoneSupongo-disassembly/SECRETS-AND-BUGS.html), but it is typed another way and only gives lives.

## The English version inside

![the English signs](imagenes/ingles.png)

Among the drawings on the disk are **LIVINGSTONE I PRESUME**, **TO BE CONTINUED** and **I PRESUME**, the one for the title. No part of the game uses them: the Spanish ones always come out.

## Livingstone says no

![the one who waits](imagenes/fig_livingstone.png) ![the answers](imagenes/fig_respuesta.png)

To "Livingstone, I presume", the man on the throne answers **"NO"**. Then comes "CONTINUARÁ" (to be continued), and he replies "OK".

## The idol, fixed

On the tape, if the first gem you lacked was the third, the idol sent you to room 23 and you ended up in 22. Here **you stay in 23**. We checked all six cases.

## It slows itself down

With fewer than 11 characters and objects on screen, the game **wastes time on purpose** (0x4B2F). That way it runs much the same with an empty room and with a full one.

## Leftovers

- A routine that writes letters upside down, another that creates characters from a list, and several more that nothing calls.
- Behind the disk's starting program there is a piece of MSX-DOS, from the computer it was made on.

## The copies

There are two other copies of the disk. The game is the same in all three. Only **four lines of sky** in the loading screen change and, in one of them, a corner of video memory that cannot be seen and is wiped as you play.
