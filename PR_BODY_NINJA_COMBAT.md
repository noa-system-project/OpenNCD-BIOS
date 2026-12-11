Ninja Combat stops with `SYSTEM HALT - EXCEPTION 02` (`2000 0002 0E76 8008 0000 0000`) in the NeoCD libretro core, right after the first load. It runs in Geolith and, in the NeoCD core, with Universe BIOS CD 3.3.

![Ninja Combat in the NeoCD core: 2.7 and patched](https://raw.githubusercontent.com/noa-system-project/OpenNCD-BIOS/b44587356084de8c80d387d9b6e49ec7e4a2f3ce/ninjacombat-neocd.png)

## What was wrong

The exception is a bus error at PC `$020E76` with `A0 = $600E00` (read with a debug build that also printed the registers on the exception screen).

- The game calls `SYSTEM_IO` with `d0 = 0` (`moveq #0,d0`) and does not restore d0 afterwards. Later it only sets the low word of d0 (`move.w #118,d0`) and builds a palette RAM address with `lsl.l #5,d0` / `adda.l d0,a0` (code at `$020E60`). So it expects the upper word of d0 to come back as 0.
- In `cdda_poll` (called from `SYSTEM_IO`), the Z80 address of the sound driver's CD-DA pair is doubled in d0 (`add.l d0,d0`) to get the transfer window offset. For Z80 addresses from `$8000` this leaves 1 in the upper word of d0 when `SYSTEM_IO` returns.
- The game then reads `$600E00` instead of palette RAM. The NeoCD core raises a bus error there; Geolith does not, which is why the game seemed to work there.

## Change (`src/bios.s`, `cdda_poll`)

Add d0 to a0 twice instead of doubling d0. d0 keeps the Z80 address (upper word 0). The cycle count is the same (`add.l Dn,Dn` + `adda.l Dn,An` and `adda.l Dn,An` × 2 are 8 + 8 each).

## Where the information came from

- The game's own code (disassembled from program RAM, game side only) and the registers at the exception.
- NeoGeo Development Wiki, [SYSTEM_IO](https://wiki.neogeodev.org/index.php?title=SYSTEM_IO): "This call does NOT save registers." The game still expects d0's upper word to come back clear. No system ROM code was examined.

## Testing

- `python3 build.py` passes.
- 11 games, 6,000 frames each from boot with a fixed input script, in Geolith 0.5.1 and the NeoCD libretro core. Every frame's picture and sound hash was compared with 2.7:
  - Ninja Combat, NeoCD core: now boots and plays (the only picture change).
  - Rally Chase, NeoCD core: the sound differs in 9 frames (3578-3586); the picture is identical. It probably builds an address from d0 the same way and now reads the intended place; not examined further.
  - Everything else is identical: Bakumatsu Roman: Gekka no Kenshi 1 and 2, Flying Power Disc, Joy Joy Kid, The King of Fighters '96, Last Resort, NAM-1975, Rally Chase (Geolith), Top Hunter, Viewpoint, and Ninja Combat in Geolith.
- Not tested: MAME, FinalBurn Neo, NeoRaine, Raine.

This contribution is offered under the zlib License.

---

## 日本語

忍者コンバットが、NeoCD core で最初のロードの直後に `SYSTEM HALT - EXCEPTION 02` で止まります（Geolith では起動します）。

- 原因：`SYSTEM_IO` の中の `cdda_poll` が、Z80 の番地を `add.l d0,d0` で 2 倍していました。そのため、`$8000` 以上の番地では d0 の上の word に 1 が残ります。ゲームは `SYSTEM_IO` の後、d0 の下の word だけを入れてパレット RAM の番地を作るので、`$600E00` を読みに行き、NeoCD core が bus error にしていました。
- 直し方：d0 を 2 倍せず、a0 に 2 回足します（cycle の数は同じ）。
- 根拠：ゲーム側のコードと、例外の時の register。Wiki の SYSTEM_IO（register を保存しない）。system ROM のコードは見ていません。
- 確かめたこと：11 本 × 2 つの core で、6,000 frame の画面と音を 2.7 と比べました。違ったのは、忍者コンバット（NeoCD core。起動するようになった）と、Rally Chase の NeoCD core の音 9 frame だけです。

この変更は zlib ライセンスで提供します。

🤖 Generated with [Claude Code](https://claude.com/claude-code)
