# How the game runs

USA version. `4:884A` means bank 4 of the source files, 16 KiB each. Labels are the disassembly's. Read from the code unless a line
says it was seen in the running game.

## Banks

The mapper (MMC3) switches 8 KiB, so the two halves of `$8000-$BFFF` can come from different source banks. `LoadPRGBank` `$FEB8`
sets both halves to one source bank. `LoadEnemyPRGBank` does not: it puts the first half of bank 4 at `$8000` (8 KiB bank 8) and
the second half of the level's enemy bank at `$A000`. `EnemyPRGBankTable` gives, by level, 8 KiB banks 11, 9, 7, 7, 9, 9: the
second halves of banks 5, 4, 3, 3, 4, 4.

So in level 1, code from bank 5's second half calls `UpdateEnemyAnimation` `4:884A`. An emulator that took both halves from one
16 KiB bank ran bank 5's data there instead, and the enemies were invisible (seen in the port).

## A frame

`NMI` `$FD1F` does a frame's work, in this order:

1. sprite DMA from `OAMBuffer`, `WriteVRAMBuffer` `$EC79`, `DecodeIRQBuffer`, the character banks from `TempCHRBanks` (`$2B-$30`);
2. `SetScroll`, `UpdateSound`, `ReadInput`;
3. `RunGameMode` `$E234`: counts `GlobalTimer` (`$23`) up and jumps through `GameModeJumpTable` by `GameMode` (`$20`: 0 legal,
   1 title, 2 demo, 3 select, 4 intro, 5 level start, 6 main game, 7 stage clear, 8 game over, 9 ending, 10 sound test);
4. `DrawEnemySprites` `5:8004`, which fills `OAMBuffer` for the next frame.

What it draws is therefore the state the previous frame left. While `NMIMutex` says that the last frame's work is still running,
the interrupt takes a short way out (`NMI_Lag`).

`DoJumpTable` `$E4F4` reads its table from behind the call that reached it, so it never returns there.

Outside the interrupt, `Reset` ends in `Reset_PRNGLoop` `$FCBC`: it adds one and then `GlobalTimer` to `PRNGValue` (`$2A`), over
and over. The random numbers therefore depend on how many cycles each frame's work left over.

## Sprites

Objects live in 32 slots of `Enemy_Sprite`, `Enemy_X`, `Enemy_XHi`, `Enemy_Y`, `Enemy_YHi` and `Enemy_Props`. A sprite number of 0
draws nothing. The players are slots 0 and 1. An enemy's own arrays (`Enemy_ID`, `Enemy_Flags`, `Enemy_HP`, ...) are 8 shorter:
enemy `n` is drawn from slot `n + 8`. Bit 6 of `Enemy_Props` flips the picture; for a player, running right clears it and running
left sets it (`HandlePlayerRunning` `3:87FE`).

`DrawSprite` `5:8068` picks its table by slot (below 10: the players' table) and by `SpriteBossModeFlag`. The slot drawn first
moves on by 13 each frame and the start in `OAMBuffer` by `$4C`. With more than eight sprites on a line this makes them take turns,
which is the flicker.

Each player's animation has its own character bank. `UpdatePlayerAnimation` takes it from `PlayerAnimationCHRBankTable` `3:8F45`
and stores it at `TempCHRBanks+4+PlayerCharacter` (0 Vampire, 1 Monster), so `$2F` and `$30` belong to the two characters. The
banks also change down the screen through the interrupt list, so the banks at the end of the NMI are not those of every sprite.

## Scrolling

- A level area is a grid of screens, `LevelAreaWidth` (`$72`) across, from `LevelLayoutPointerTable` `$CEA8`; the picture is at
  `CurScreenX`, `CurScreenY`. In a cell, bit 7 marks the top screen, bit 6 the bottom one, and the low six bits choose the
  background. Level layouts are data: nothing in the game generates them.
- The picture follows the players. `HandlePlayerMovementX` `3:80D1` saves the scroll in `SaveScrollX` and `SaveScrollY` and clears
  `ScrollDirectionFlags`. `UpdatePlayerScrollY` `3:9598` adds a player's vertical speed to the scroll where `LevelScrollFlags`
  allows (bit 2 down, bit 3 up), and stops at the top and bottom screens.
- What the scroll moved by is taken off the other player (`MoveOtherPlayerYScroll` `3:9502`) and the enemies (`MoveEnemies`
  `3:9C2C`). Code that changes the scroll by itself breaks that.
- `UpdateLevelScroll` `$CF57` puts the newly visible tiles and attributes into `VRAMBuffer` and their collision into
  `CollisionBuffer`.
- `AddIRQBufferRegion` `$D7A4` and `RemoveIRQBufferRegion` `$D7F8` keep the list of screen regions, each with a height and a
  routine. `Enemy34_Sub0` `4:8E19` is a floor that scrolls at its own speed, made as an enemy: it adds and removes its region as
  the picture moves.

## Enemies

`CheckLevelEnemies` reads the enemies at the edge that scrolls into view. For each area, `LevelEnemyLayoutDataPointerTable`
`3:9CBB` gives, by screen, an offset into the list from `LevelEnemyDataPointerTable` `3:9CDF`. An entry is three bytes:

| byte | meaning |
|---|---|
| 0 | position on the screen in 16 pixels: high nibble across, low nibble down; 0 for no enemies |
| 1 | low five bits the enemy's slot; bit 6 comes in from the left; bit 7 the screen's last entry |
| 2 | `Enemy_ID` |

An entry whose slot is in use is skipped. `SpawnLevelEnemy` `3:9F2C` fills the slot, with `EnemyInitialFlags` `3:9F68` and
`EnemyInitialHP` `3:9FC4`.

## The player in a level

`ControlPlayer` `3:8311` runs `HandlePlayerMode` for both players. `HandePlayerState` `3:8676` jumps by `PlayerState` to
`PlayerStateSub0` ... `PlayerStateSubB`; `SetPlayerState` `3:8DD8` changes it.

## The status display

Bank 1 prepares one row of tiles at a time in `HUDVRAMBuffer` (`DrawHUDRowSub` `1:80C0`: border, score and lives, health, border),
and `WriteHUD` `$D9CF` sends it. It can change its place on the screen (`HUDPositionCur`, `HUDPositionNext`).

## Title and player select

`TitleMonstersOutSub1` `1:B9CE` moves the small monsters that jump out on the title. `MoveSelectEnemies` `5:B331` runs the eyes of
the player select screen, which use the players' animation variables under other names (`SelectEyeTimer`, `SelectEyeMode`).
