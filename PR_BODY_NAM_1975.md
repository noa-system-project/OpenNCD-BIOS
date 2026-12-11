NAM-1975 stays on a black screen after the first load (Geolith and the NeoCD libretro core). With Universe BIOS CD 3.3 it shows the intro and the demo.

![NAM-1975: 2.7 and patched](https://raw.githubusercontent.com/noa-system-project/OpenNCD-BIOS/b44587356084de8c80d387d9b6e49ec7e4a2f3ce/nam1975-boot.png)

## What was wrong

- NAM-1975 has `$114 = 1` in its header (eye-catcher done by the game). 2.7 then hands it USER request 1 at the first `SYSTEM_RETURN`.
- In its request 1 code the game sets `$10FE8C` to 1 and waits for it to become 0 (`$9846`: `move.b #1,$10FE8C`, then `tst.b $10FE8C` / `bne`). Nothing in the game clears it, and 2.7 does not either, so it waits forever (`BIOS_SYSTEM_MODE` = 0; the game's vblank goes to `SYSTEM_INT1`).
- With Universe BIOS CD 3.3, watched from the outside (emulator save states every 50 frames), `BIOS_USER_REQUEST` goes from 0 straight to 2 for this game. Request 1 is never given.

## Change (`src/bios.s`, `system_return`)

Do not give request 1. After request 0 the demo starts directly, also when `$114 = 1`. Of the 11 games I have, only NAM-1975 has `$114 = 1`.

## Where the information came from

- The game's own code (game side only), its header, and the RAM values above.
- What Universe BIOS CD 3.3 does with this game, compared from the outside in an emulator (`BIOS_USER_REQUEST` over time). No system ROM code was disassembled, decompiled or traced. Please judge whether this source is acceptable for the project.
- NeoGeo Development Wiki, [68k program header](https://wiki.neogeodev.org/index.php?title=68k_program_header) for `$114`. `$10FE8C` is not listed in [BIOS RAM locations](https://wiki.neogeodev.org/index.php?title=BIOS_RAM_locations).

## Testing

- `python3 build.py` passes.
- 11 games, 6,000 frames each from boot with a fixed input script, in Geolith 0.5.1 and the NeoCD libretro core:
  - NAM-1975: now shows the intro and the demo, and can be played to the end of a credit (both cores).
  - With this change one compare and one branch fewer run at the first `SYSTEM_RETURN`, so the timing shifts by a few cycles. In several games the sound frames, blinking text and CPU play drift compared with 2.7 (checked by eye: same scenes, different phase).
  - To check that nothing else changes, I also built a local variant that keeps the compare and the branch (same timing as 2.7) and only skips request 1. With it, every frame's picture and sound hash of the other 10 games is identical to 2.7 in both cores. Only NAM-1975 differs.
- Not tested: MAME, FinalBurn Neo, NeoRaine, Raine. No other game with `$114 = 1` tested.

This contribution is offered under the zlib License.

---

## 日本語

NAM-1975 が、最初のロードの後ずっと黒い画面のままになります（Geolith・NeoCD core）。Universe BIOS CD 3.3 では、オープニングとデモが出ます。

- 原因：header の `$114` が 1（eye-catcher をゲームが出す）なので、2.7 は最初の `SYSTEM_RETURN` で user request 1 を出します。ゲームは request 1 の中で `$10FE8C` に 1 を書き、0 になるのを待ちますが、誰も 0 にしないので止まっていました。
- Universe BIOS CD 3.3 で外から見ると、このゲームには request 1 を出さず、0 から 2 へ進みます。
- 直し方：request 1 を出さずに、すぐデモへ進みます。
- 根拠：ゲーム側のコードと RAM の値。Universe BIOS の動きを emulator の state で外から見た結果。system ROM のコードは見ていません。この根拠で良いかの判断は、お任せします。
- 確かめたこと：NAM-1975 は両方の core で動くようになりました。時間が少し変わるため、ほかのゲームでは点滅や乱数の位相がずれます。そこで、時間を 2.7 と同じにした手元の版でも比べました。ほかの 10 本は、全 frame が 2.7 と同じでした。

この変更は zlib ライセンスで提供します。

🤖 Generated with [Claude Code](https://claude.com/claude-code)
