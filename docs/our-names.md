# Our names

What the port calls the game's code, where that differs from the disassembly. The disassembly's name is the one to use; ours go
when the port reads its addresses from `config/`. Port functions named by address alone (`override_func_D104`) are not listed.

## Misleading files

| port file | says | is |
|---|---|---|
| `levelgen_overrides.c` | procedural level generator | the player's control and states; levels are data |
| `level_overrides.c` | level and metatile builder | the status display |
| `player_overrides.c` | player physics and level collision | scrolling the level's tiles, attributes and collision in |
| `entity_spawn.c` | entity spawner of the main loop | the monsters that jump out on the title |
| `engine_overrides.c`, `$8E19` | camera manager | the floor that scrolls by itself, enemy `$34` |

## Functions

| address | port | disassembly |
|---|---|---|
| `1:80C0` | `override_func_80C0_b1_build` | `DrawHUDRowSub` |
| `1:80FF` | `override_func_80FF_b1_next_row` | `DrawHUDRowSub_NextRow` |
| `1:81B0` | `override_func_81B0_b1_digit_row` | `DrawHUDScoreSub` |
| `1:821E` | `override_func_821E_b1_setup_ptrs` | `GetHUDBGDataPointers` |
| `1:8238` | `override_func_8238_b1_metatile_lookup` | `GetHUDBGDataOffset` |
| `1:824C` | `override_func_824C_b1_strip_copy` | `DrawHUDBGP1` |
| `1:825A` | `override_func_825A_b1_strip_copy2` | `DrawHUDBGP2` |
| `3:80D1` | `override_func_80D1_b3_build` | `HandlePlayerMovementX` |
| `3:82A0` | `override_func_82A0_b3_read_levelbyte` | `GetCurrentScreen` |
| `3:8311` | `override_func_8311_b3_levelgen` | `ControlPlayer` |
| `3:833F` | `override_func_833F_b3_mirror` | `UpdateKey` |
| `3:8380` | `override_func_8380_b3_track` | `UpdatePlayerRespawn` |
| `3:83FF` | `override_func_83FF_b3_segments` | `HandlePlayerAttack` |
| `3:8533` | `override_func_8533_b3_dispatch` | `HandlePlayerMode` |
| `3:85B8` | `override_func_85B8_b3_column_step` | `PlayerModeSub3` |
| `3:85F6` | `override_func_85F6_b3_spawn` | `DropKey` |
| `3:8676` | `override_func_8676_b3_dispatch` | `HandePlayerState` |
| `3:8734` | `override_func_8734_b3_coltype_handler` | `PlayerStateSub0` |
| `3:87A4` | `override_func_87A4_b3_coltype1` | `PlayerStateSub1` |
| `3:87FE` | `override_func_87FE_b3_colpos` | `HandlePlayerRunning` |
| `3:896F` | `override_func_896F_b3_coltype2` | `PlayerStateSub2` |
| `3:89F5` | `override_func_89F5_b3_coltype3` | `PlayerStateSub3` |
| `3:8A81` | `override_func_8A81_b3_coltype9` | `PlayerStateSub9` |
| `3:8AC3` | `override_func_8AC3_b3_coltype4` | `PlayerStateSub4` |
| `3:8B39` | `override_func_8B39_b3_coltype8` | `PlayerStateSub8` |
| `3:8B6F` | `override_func_8B6F_b3_coltype5` | `PlayerStateSub5` |
| `3:8C04` | `override_func_8C04_b3_coltype6` | `PlayerStateSub6` |
| `3:8C9F` | `override_func_8C9F_b3_coltype7` | `PlayerStateSub7` |
| `3:8CE5` | `override_func_8CE5_b3_coltype10` | `PlayerStateSubA` |
| `3:8D38` | `override_func_8D38_b3_coltype11` | `PlayerStateSubB` |
| `3:8D6E` | `override_func_8D6E_b3_advance_col` | `SetPlayerRespawn` |
| `3:8DD8` | `override_func_8DD8_b3_set_coltype` | `SetPlayerState` |
| `3:9502` | `override_func_9502_b3_apply_offset` | `MoveOtherPlayerYScroll` |
| `3:952C` | `override_func_952C_b3_track_step` | `MovePlayerYVel_CheckDir` |
| `3:9598` | `override_func_9598_b3_apply_scroll` | `UpdatePlayerScrollY` |
| `3:95AC` | `override_func_95AC_b3_cam_scroll` | `UpdatePlayerScrollYSub` |
| `3:9C2C` | `override_func_9C2C_b3_obj_camshift` | `MoveEnemies` |
| `4:8E19` | `override_func_8E19_scroll` | `Enemy34_Sub0` |
| `5:8004` | `override_func_8004_sprite_sched` | `DrawEnemySprites` |
| `5:8068` | `override_func_8068_sprite_emit` | `DrawSprite` |
| `7:D7A4` | `override_func_D7A4_seg_insert` | `AddIRQBufferRegion` |
| `7:D7F8` | `override_func_D7F8_seg_remove` | `RemoveIRQBufferRegion` |
| `7:D9CF` | `override_func_D9CF_bg_flush` | `WriteHUD` |
| `7:EC79` | `override_func_EC79_vram_flush` | `WriteVRAMBuffer` |

## Addresses without a label

| address | port | what is there |
|---|---|---|
| `5:8002` | `override_func_8002_b5_sprite_emit_loop` | two of the `nop`s before `DrawEnemySprites` |
| `7:DE05` | `override_func_DE05` | `UpdateLevelCollision_Horiz_TopTile2+8` |

Some tables count from 1 and are read from before their first entry, so the port's literal is lower than the label: `$815B`, `$95B2`
and `$A525` (two bytes before `SpriteDataPlayerPointerTable`, `SpriteDataEnemyPointerTable`, `SpriteDataBossPointerTable`), `$D925`
(`IRQHeightTable-1`) and `$EC73` (`WriteVRAMBufferPPU_CTRLTable-1`). `$8935` is `PlayerSlopeXVelTable+$C`.

## Memory

| address | our notes said | disassembly |
|---|---|---|
| `$0500` | task state | `Enemy_Sprite`, the sprite number |
| `$0560` | per-task physical bank | `Enemy_X` |
| `$071E`, `$0720` | animation counter, task substep | `PlayerAnimTimer`, `PlayerAnimOffs` |
| `$0734` | character bank selector | `PlayerCharacter`; it selects the bank too |
