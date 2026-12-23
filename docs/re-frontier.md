# RE frontier: Monster in My Pocket (USA, NES)

What is known of the game, in the order a port needs it. The port's own work (its interpreter, native code and tests) is in its
repository. `re-verified` means checked against the real ROM or the running game.

## rom

### rom-identity — The exact ROM, rebuilt from the source
- status: re-verified
- deps:
- evidence: the USA version assembles to the ROM's payload byte for byte, CRC32 E542E3CF, mapper 4 (tools/check_build.py)
- where: monster.asm, tools/check_build.py
- gap:

### prg-banks — Which code is mapped where
- status: re-verified
- deps: rom-identity
- evidence: LoadPRGBank and LoadEnemyPRGBank read; a port that paired the halves ran the wrong 884A and lost the enemies, and mapping them apart brought the enemies back
- where: docs/notes/engine.md (Banks)
- gap:

## frame

### frame-order — What a frame does, and in which order
- status: re-verified
- deps: prg-banks
- evidence: NMI, RunGameMode and Reset read; the port's older host ran 25,000 frames beside an emulator without an unexplained difference in the memory it compared
- where: docs/notes/engine.md (A frame)
- gap:
- notes: that comparison left out what PRNGValue reaches (sprites, objects, the stack), so it says nothing of them

### random-numbers — How cycle timing reaches the game
- status: re-partial
- deps: frame-order
- evidence: Reset_PRNGLoop steps PRNGValue between interrupts; leaving the loop out made the numbers diverge
- where: docs/notes/engine.md (A frame)
- gap: the places that read PRNGValue are not listed

## play

### sprites — From object slots to sprites
- status: re-verified
- deps: frame-order
- evidence: DrawEnemySprites and DrawSprite read; native versions matched the original's sprite memory and picture where compared
- where: docs/notes/engine.md (Sprites)
- gap:

### scrolling — How the picture moves and what moves with it
- status: re-partial
- deps: frame-order
- evidence: UpdatePlayerScrollY, MoveEnemies and UpdateLevelScroll read; native versions matched selected states
- where: docs/notes/engine.md (Scrolling)
- gap: automatic scrolling (HandleAutoScrollY) and the elevator are not described

### enemy-placement — Which enemies a level holds, and where
- status: re-partial
- deps: prg-banks, scrolling
- evidence: CheckLevelEnemies and SpawnLevelEnemy read
- where: docs/notes/engine.md (Enemies)
- gap: the format has not been checked by decoding every area

### player-states — What each player state does
- status: todo
- deps: frame-order
- evidence: the states are labelled in the disassembly
- where: prg3.asm
- gap: no notes

### select-to-level — From player select to the first level
- status: todo
- deps: frame-order
- evidence:
- where: prg2.asm
- gap: the port's picture broke in this cutscene and the cause was not found; how it uses character banks is unread
