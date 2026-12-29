#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego. Las cifras las comprueba tests/test_web.py."""

NOMBRE = 'Livingstone Supongo (MSX2)'
EDITOR = 'Opera Soft'
ANIO = 1986
REPOSITORIO = 'https://github.com/antxiko/LivingstoneSupongoMSX2-disassembly'
SHA1 = '429605bb0ec6285aaaeecc762c31fe234b9e269b'
TAM = 33280
CODIGO = 12098
DATOS = 21182
RUTINAS = 705
INSTRUCCIONES = 5655
COMENTARIOS = 4973


def densidad(idioma):
    """El porcentaje comentado, con la coma o el punto de cada idioma."""
    d = "%.1f" % (100.0 * COMENTARIOS / INSTRUCCIONES)
    return d.replace(".", ",") if idioma == "es" else d


PIE_LEGAL = {'es': '<em>Livingstone Supongo (MSX2)</em> es un juego de Opera Soft de 1986 para MSX. Todos los derechos sobre el juego siguen '
       'siendo de sus titulares. Este trabajo es de preservaci&oacute;n, estudio y documentaci&oacute;n, y la imagen del '
       'original no se distribuye.',
 'en': '<em>Livingstone Supongo (MSX2)</em> is a 1986 Opera Soft game for the MSX. All rights in the game remain with their '
       'holders. This is preservation, study and documentation work, and the image of the original is not distributed.'}

PORTADA = {'es': {'titulo': 'Livingstone Supongo para MSX2 - desensamblado comentado',
        'claim': 'El mismo viaje, ahora con <b>256 colores</b>. Con un <b>truco escondido</b>, explicado paso a paso, unos '
                 'letreros <b>en ingl&eacute;s que no salen nunca</b> y un fallo de la cinta que aqu&iacute; ya no est&aacute;.',
        'ficha': ['Opera Soft - <b>1986</b>',
                  '<b>un</b> jugador',
                  '<b>disco</b> que arranca solo',
                  '<b>MSX2</b>',
                  'Volcado <b>429605bb...</b>'],
        'aviso': '<b>Aqu&iacute; no hay capturas de otro emulador.</b> Cada imagen sale de <b>los datos del disco</b> o de '
                 '<b>ejecutarlo</b> en un emulador nuestro.'},
 'en': {'titulo': 'Livingstone Supongo for MSX2 - commented disassembly',
        'claim': 'The same journey, now in <b>256 colours</b>. With a <b>hidden cheat</b> spelled out step by step, some '
                 '<b>English signs that never show up</b>, and a bug from the tape that is gone here.',
        'ficha': ['Opera Soft - <b>1986</b>',
                  '<b>one</b> player',
                  'self-booting <b>disk</b>',
                  '<b>MSX2</b>',
                  'Dump <b>429605bb...</b>'],
        'aviso': "<b>There are no screenshots from another emulator here.</b> Every picture comes from <b>the disk's own "
                 'data</b> or from <b>running it</b> on an emulator of ours.'}}

PAGINAS = [[('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego', 'keys, weapons and the idol', 'teclas, armas y el &iacute;dolo'),
  ('THE-MAP.html', 'EL-MAPA.html', 'The map', 'El mapa', 'all 61 rooms, and a route', 'las 61 salas, y un recorrido'),
  ('THE-DANGERS.html',
   'LOS-PELIGROS.html',
   'The dangers',
   'Los peligros',
   'everyone who wants you dead',
   'todos los que te quieren mal'),
  ('THE-SOUND.html',
   'EL-SONIDO.html',
   'The sound',
   'El sonido',
   'one tune and nine effects',
   'una m&uacute;sica y nueve efectos'),
  ('THE-TEXTS.html', 'LOS-TEXTOS.html', 'The texts', 'Los textos', 'the few there are, translated', 'los pocos que hay'),
  ('THE-TWO-VERSIONS.html',
   'LAS-DOS-VERSIONES.html',
   'The two versions',
   'Las dos versiones',
   'what changes and what does not',
   'qu&eacute; cambia y qu&eacute; no')],
 [('SECRETS-AND-BUGS.html',
   'SECRETOS-Y-FALLOS.html',
   'Secrets and bugs',
   'Secretos y fallos',
   'endless lives, and an English version nobody saw',
   'vidas sin fin, y una versi&oacute;n inglesa que no sali&oacute;')],
 [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro', 'how it is made', 'c&oacute;mo est&aacute; hecho')]]

VIEJAS = {}

LOGOTIPO = 'pantalla_carga.png'
