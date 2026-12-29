; ==========================================================================
; LIVINGSTONE SUPONGO - MSX2 (Opera Soft) - el arranque
; ==========================================================================
; Generado por tools/mkasm.py a partir del trazado de flujo real.
; Los comentarios provienen de tools/../src/*.notes y estan anclados a
; direccion, de modo que sobreviven a un retrazado.
; ==========================================================================

	org 0x0c000


; ----------------------------------------------------------------------
; DATOS cabecera: La de un disco: OPERA SA, dos caras de sectores de 512 bytes
;   0xc000..0xc01e  (30 bytes)
DATA_cabecera:
	defb 0ebh,0feh,090h,04fh,050h,045h,052h,041h,020h,053h,041h,000h,002h,002h,001h,000h	; c000  ...OPERA SA.....
	defb 002h,070h,000h,0d0h,002h,0f8h,002h,000h,009h,000h,001h,000h,000h,000h	; c010  .p............

; ======================================================================
; CODIGO 0xc01e..0xc0f7  (217 bytes)
; ======================================================================


arranca:		; Lo llama la ROM del disco; con acarreo, a cargar
	ret nc			;c01e   ; la primera vez vuelve: todavia no hay que arrancar
	ld sp,0d500h		;c01f   ; la pila, debajo del sistema del disco
	ld a,008h		;c022   ; SCREEN 8, de 256 colores
	ld ix,000d1h		;c024   ; CHGMOD
	call llama_a_la_subrom		;c028   ; la rutina IX de la otra ROM
	call sin_sprites		;c02b   ; el registro 8 del chip de video
	ld ix,00041h		;c02e   ; DISSCR: apaga la pantalla
	call llama_a_la_bios		;c032   ; la rutina IX
	ld a,022h		;c035   ; el color del borde
	ld (0f3ebh),a		;c037
	ld ix,00111h		;c03a   ; CHGCLR
	call llama_a_la_subrom		;c03e   ; la rutina IX de la otra ROM
	call 0f368h		;c041   ; la ROM del disco, a la vista
	xor a			;c044   ; desde el principio
	call lee_la_memoria_de_video		;c045   ; 256 sectores, de 32 en 32
	xor a			;c048   ; A a cero, y sin acarreo
	ld de,00100h		;c049   ; el juego empieza en 0x0100
	ld (0c0f7h),de		;c04c   ; direccion donde toca copiar
lee_el_juego:		; 32 sectores a 0x8000, y de ahi a su sitio
	push af			;c050   ; guarda A y banderas mientras llama a la BIOS
	push af			;c051   ; guarda A y banderas mientras llama a la BIOS
	call 0f368h		;c052
	pop af			;c055   ; A y banderas otra vez: el primer sector es el 257
	inc a			;c056   ; el primer sector es el 257
	ld e,a			;c057
	xor a			;c058   ; A a cero, para DSKIO: lee sectores
	ld d,001h		;c059   ; 0x0100 mas E
	ld b,020h		;c05b   ; 16 KB
	ld hl,08000h		;c05d   ; donde lee
	ld c,0f8h		;c060   ; disco de 80 pistas, una cara
	call 04010h		;c062   ; DSKIO: lee sectores
	call 0f36bh		;c065   ; la RAM otra vez
	ld hl,08000h		;c068
	ld de,(0c0f7h)		;c06b   ; direccion donde toca copiar
	ld bc,04000h		;c06f   ; 16 KB
	ldir		;c072   ; copia BC bytes de HL a DE en: direccion donde toca copiar
	ld (0c0f7h),de		;c074   ; direccion donde toca copiar
	pop af			;c078   ; A y banderas otra vez: van dos trozos
	cp 020h		;c079   ; van dos trozos?
	jp z,00100h		;c07b   ; al juego
	add a,020h		;c07e
	jr lee_el_juego		;c080   ; 32 sectores a 0x8000, y de ahi a su sitio
lee_la_memoria_de_video:		; 256 sectores, de 32 en 32
	xor a			;c082   ; A a cero, y sin acarreo
un_trozo_de_video:		; 16 KB
	push af			;c083   ; guarda A y banderas: hace falta para otra cosa
	inc a			;c084
	ld e,a			;c085
	xor a			;c086   ; A a cero, para DSKIO
	ld d,a			;c087
	ld b,020h		;c088
	ld hl,08000h		;c08a
	ld c,0f8h		;c08d
	call 04010h		;c08f   ; DSKIO
	pop af			;c092   ; A y banderas otra vez, como en 0xC083
	push af			;c093   ; guarda A y banderas: hace falta para otra cosa
	ld e,a			;c094
	ld d,000h		;c095
	sla e		;c097   ; x 2: DSKIO
	rl d		;c099
	xor a			;c09b   ; A a cero, y sin acarreo
	di			;c09c   ; sin interrupciones mientras: el sector por 2
	ld b,a			;c09d
	ld hl,08000h		;c09e
	push af			;c0a1   ; guarda A y banderas: hace falta para otra cosa (el sector por 2)
	push de			;c0a2   ; guarda DE: hace falta para otra cosa (el sector por 2)
	rl e		;c0a3   ; el sector por 2, por 4 y por 8: que trozo de 16 KB
	rl d		;c0a5
	rl e		;c0a7
	rl d		;c0a9
	ld a,d			;c0ab
	and 007h		;c0ac
	out (099h),a		;c0ae   ; al VDP
	ld a,08eh		;c0b0   ; el registro 14: ese trozo
	out (099h),a		;c0b2   ; al VDP
	pop de			;c0b4   ; DE otra vez: al VDP
	pop af			;c0b5   ; A y banderas otra vez: al VDP
	out (099h),a		;c0b6   ; al VDP
	ld a,e			;c0b8
	and 03fh		;c0b9
	or 040h		;c0bb   ; para escribir
	out (099h),a		;c0bd   ; al VDP
	ld c,098h		;c0bf
	ld e,040h		;c0c1   ; 64 veces 256
a_la_vram:		; 256 bytes cada vez
	otir		;c0c3
	dec e			;c0c5
	jr nz,a_la_vram		;c0c6   ; no: 256 bytes cada vez
	ei			;c0c8   ; vuelven las interrupciones, y con ellas la musica
	pop af			;c0c9   ; A y banderas otra vez: ya esta la pantalla de carga
	add a,020h		;c0ca
	cp 080h		;c0cc   ; ya esta la pantalla de carga?
	jr nz,sigue_el_video		;c0ce   ; no: hasta dar la vuelta
	push af			;c0d0   ; guarda A y banderas mientras llama a llama_a_la_bios
	xor a			;c0d1   ; A a cero, para la rutina IX
	ld ix,00044h		;c0d2   ; ENASCR: enciende la pantalla, y sigue leyendo
	call llama_a_la_bios		;c0d6   ; la rutina IX
	pop af			;c0d9   ; A y banderas otra vez, como en 0xC0D0
sigue_el_video:		; Hasta dar la vuelta
	or a			;c0da
	jr nz,un_trozo_de_video		;c0db   ; no: 16 KB
	ret			;c0dd   ; fin de sigue_el_video
sin_sprites:		; El registro 8 del chip de video
	di			;c0de   ; sin interrupciones mientras: sin sprites y con toda la memoria
	ld a,0aah		;c0df   ; sin sprites y con toda la memoria
	out (099h),a		;c0e1   ; al VDP
	ld a,088h		;c0e3
	out (099h),a		;c0e5   ; al VDP
	ei			;c0e7   ; vuelven las interrupciones, y con ellas la musica
	ret			;c0e8   ; fin de sin_sprites
llama_a_la_subrom:		; La rutina IX de la otra ROM
	ld iy,(0faf7h)		;c0e9
	jp 0001ch		;c0ed   ; BIOS CALSLT - Executes inter-slot call | CALSLT: llama a otra ranura
llama_a_la_bios:		; La rutina IX
	ld iy,(0fcc0h)		;c0f0
	jp 0001ch		;c0f4   ; BIOS CALSLT - Executes inter-slot call | CALSLT: llama a otra ranura

; ----------------------------------------------------------------------
; DATOS donde_va: Direccion donde toca copiar
;   0xc0f7..0xc0f9  (2 bytes)
DATA_donde_va:
	defb 000h,000h	; c0f7

; ----------------------------------------------------------------------
; DATOS restos: Un trozo de MSX-DOS, COMMAND.COM, de quien hizo el disco
;   0xc0f9..0xc200  (263 bytes)
DATA_restos:
	defb 000h,000h,000h,000h,000h,000h,000h,0d3h,0c9h,00eh,009h,0cdh,005h,000h,0c3h,072h	; c0f9  ...............r
	defb 0d0h,021h,052h,0d3h,011h,0e7h,0d3h,0afh,0cdh,06ah,0cdh,0e5h,011h,081h,000h,006h	; c109  .!R......j......
	defb 0ffh,07eh,012h,004h,023h,013h,0feh,00dh,020h,0f7h,078h,032h,080h,000h,0e1h,0cdh	; c119  .~..#... .x2....
	defb 01ah,0ceh,032h,0e4h,0d3h,011h,05ch,000h,03eh,001h,0cdh,06ah,0cdh,0cdh,01ah,0ceh	; c129  ..2...\.>..j....
	defb 032h,0e5h,0d3h,011h,06ch,000h,03eh,001h,0cdh,06ah,0cdh,0cdh,01ah,0ceh,032h,0e6h	; c139  2...l.>..j....2.
	defb 0d3h,0afh,032h,07ch,000h,021h,0e7h,0d3h,07eh,0b7h,020h,026h,023h,07eh,0feh,020h	; c149  ..2|.!..~. &#~. 
	defb 0c8h,021h,09ah,0d0h,00eh,00fh,006h,008h,011h,0e8h,0d3h,01ah,0beh,020h,009h,023h	; c159  .!........... .#
	defb 013h,010h,0f8h,05eh,023h,056h,0ebh,0e9h,023h,010h,0fdh,023h,023h,00dh,020h,0e6h	; c169  ...^#V..#..##. .
	defb 018h,016h,0feh,0ffh,011h,087h,0d1h,0cah,002h,0c4h,05fh,01dh,023h,07eh,0feh,020h	; c179  .........._.#~. 
	defb 020h,006h,00eh,00eh,0cdh,005h,000h,0c9h,03ah,0f0h,0d3h,0feh,020h,020h,02fh,011h	; c189   .......:...  /.
	defb 0f0h,0d3h,006h,003h,0cdh,00ch,0ceh,011h,00ch,0d4h,00eh,01ah,0cdh,005h,000h,00eh	; c199  ................
	defb 011h,011h,0e7h,0d3h,0cdh,005h,000h,0b7h,020h,014h,021h,041h,0d3h,0cdh,0cdh,0c4h	; c1a9  ........ .!A....
	defb 028h,032h,021h,03eh,0d3h,0cdh,0cdh,0c4h,028h,07ch,00eh,012h,018h,0e3h,011h,0a3h	; c1b9  (2!>....(|......
	defb 0d1h,0c3h,002h,0c4h,011h,015h,0d4h,006h,003h,0cdh,008h,0cah,0c0h,011h,00ch,0d4h	; c1c9  ................
	defb 00eh,00fh,0cdh,005h,000h,021h,000h,000h,022h,02dh,0d4h,022h,02fh,0d4h,023h,022h	; c1d9  .....!.."-."/.#"
	defb 01ah,0d4h,0afh,0c9h,021h,01bh,0d6h,006h,014h,0afh,077h,023h,010h,0fch,011h,054h	; c1e9  ....!.....w#...T
	defb 0d6h,021h,051h,0d3h,04eh,006h,000h	; c1f9
