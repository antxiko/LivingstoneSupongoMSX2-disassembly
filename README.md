# Livingstone Supongo (MSX2) - commented disassembly

*(También [en español](README.es.md).)*

The commented disassembly of **Livingstone Supongo (MSX2)** (Opera Soft, 1986) for the MSX, a self-booting disk.

- **100 %** of the binary explained: 12,098 bytes of code and 21,182 of named data; not one byte unassigned.
- **87.9 %** of the instructions commented, 705 routines and labels.
- The listing reassembles into the dump **byte for byte** (`make verify`).
- A hidden cheat, step by step: **endless lives and 17 kinds of enemies frozen**: [SECRETS AND BUGS](docs/SECRETS-AND-BUGS.md).
- All 61 rooms on one map, in 256 colours: [THE MAP](docs/THE-MAP.md).
- What changes from the MSX1 tape: [THE TWO VERSIONS](docs/THE-TWO-VERSIONS.md).
- Every picture and sound comes from reading the disk or running it on our own emulator.

The site: <https://antxiko.github.io/LivingstoneSupongoMSX2-disassembly/>
(in Spanish: <https://antxiko.github.io/LivingstoneSupongoMSX2-disassembly/es/>).

## Rebuilding it

The image of the original is not distributed. Put yours in the root as `livingstone_msx2.dsk` (sha1 `429605bb...`) and run `make`. The details are in [UNDER THE HOOD](docs/UNDER-THE-HOOD.md).

## Legal

The game belongs to its rights holders. The licence in `LICENSE` covers only the tools, comments, analysis and documentation here. See [LEGAL-NOTICE.md](LEGAL-NOTICE.md).
