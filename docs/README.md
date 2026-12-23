# docs in this fork

This fork of Yoshimaster96's disassembly also carries what a PC port of the game
([Mimp](https://github.com/SomeoneIsWorking/mimp)) knows about it. The files below, `config/`, `tools/` and `.gitignore` are the
port's, no part of upstream, in our own words. Built with AI assistance (Claude and other LLMs). Upstream has no licence, so its
text stays its author's.

| file | what |
|---|---|
| `re-frontier.md` | what is known of the game, with evidence and gaps |
| `notes/engine.md` | a frame, banks, sprites, scrolling, enemies |
| `our-names.md` | what the port calls things, beside the disassembly's names |
| `prior-art.md` | other work on this ROM |
| `../config/` | the labels the port uses, as a symbol map |
| `../tools/check_build.py` | assembles, compares with your own ROM, checks the symbol map |

Bring your own ROM: `python3 tools/check_build.py <asm6f> <rom.nes>`.

## Progress

The disassembly covers the whole ROM, and the USA version rebuilds the program and character ROM byte for byte (iNES payload
CRC32 `E542E3CF`, asm6f at `fd03633`). There is no C in it.

| bank | labels | named by meaning |
|---|---:|---:|
| 0 | 71 | 100% |
| 1 | 214 | 100% |
| 2 | 327 | 100% |
| 3 | 956 | 100% |
| 4 | 1,043 | 100% |
| 5 | 672 | 100% |
| 6 | 537 | 100% |
| 7 | 745 | 100% |
| all | 4,565 | 100% |

"Named by meaning" counts labels that are not made from an address; names such as `Enemy34_Sub0` count. Our notes describe the
frame, the banks, sprites, scrolling and enemy placement; the enemies, bosses, sound and cutscenes have none.
