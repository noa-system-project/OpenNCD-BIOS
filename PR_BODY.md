Fix the loading screens that a game brings along at `$120000` (hardware mode). Found with Bakumatsu Roman: Gekka no Kenshi and Gekka no Kenshi 2 (The Last Blade 1 and 2).

## What was wrong

1. **The text tiles (id 1) were copied without byteswapping.** In these games the lettering of the loading screen ("Bakumatsu Roman", "Now Loading") looked torn: every pair of tile lines was swapped.
2. **When such a loading screen ended, the old text tiles showed through the game's map.** The tiles and palettes that the screen borrowed are put back at the end of the load, but the game's text map still shows the loading screen. For about half a second (until the game draws its next screen) the whole picture was covered with the previous text tiles.

Loading screen lettering (top: 2.7, bottom: patched):

![Loading screen lettering: 2.7 and patched](https://raw.githubusercontent.com/noa-system-project/OpenNCD-BIOS/9fadf0e7ff021948fcc14f5cab298a6ebc7f06a1/loading-screen-lettering.png)

The frame after the load (left: last loading frame with 2.7, middle: 2.7, right: patched):

![The frame after the load: 2.7 and patched](https://raw.githubusercontent.com/noa-system-project/OpenNCD-BIOS/9fadf0e7ff021948fcc14f5cab298a6ebc7f06a1/loading-screen-end.png)

(NeoCD libretro core, Gekka no Kenshi. The images are on a separate branch of our fork and are not part of this pull request.)

## Changes (`src/cdsys.s` only)

- `gs_begin`: byte `i` of the tile data is taken from `i ^ 1`.
- `gs_end`: before the tiles and palettes are put back, the visible part of the text map (columns 1-38, rows 2-29) is filled with tile `$FF`. `VRAM_MOD` is saved and restored. Only `VRAM_ADDR`, `VRAM_RW` and `VRAM_MOD` are used, as elsewhere in the BIOS.

## Where the information came from

- Change 1: NeoGeo Development Wiki, [Logo file](https://wiki.neogeodev.org/index.php?title=Logo_file), "Fix tiles data format": *"Like the regular fix graphics format, but byteswapped."* The patched result was also checked against what the same game leaves in fix memory under Universe BIOS CD 3.3 (tiles `$101`-`$2F0` are identical).
- Change 2: what the game finds in VRAM right after such a load when it runs with another system ROM (Universe BIOS CD 3.3). This was compared **from the outside**, using emulator save states (the fix map and registers after the load). No system ROM code was disassembled, decompiled or traced. Please judge whether this source is acceptable for the project.
- The emulator sources (Geolith) were read only for the hardware behaviour (transfer window, DMA), and to find where the state data is stored.

## Testing

- `python3 build.py` passes.
- Emulators (libretro cores, run headless through a frame-by-frame test harness):
  - Geolith 0.5.1 (`geolith_cd_system_type = cdz`)
  - NeoCD libretro core (`neocd.bin (Unknown)`, CD loading not skipped)
- Games:
  - **Gekka no Kenshi 1 and 2**: the loading screens after the title and after the character select are drawn correctly. When a load ends, the picture goes black instead of showing old tiles. Both emulators.
  - **Flying Power Disc, Joy Joy Kid, Last Resort, Rally Chase, Top Hunter, Viewpoint**: 6,000 frames each from boot, with a fixed input script. Every frame's picture and sound hash is identical to 2.7, in both emulators. These games do not use `$120000`.
- **Not tested**: MAME, FinalBurn Neo, NeoRaine and Raine. Art of Fighting 3 (Ryuuko no Ken Gaiden), the game that led to the `$120000` support in 2.7, is also not tested. Its loading screen tiles will now be byteswapped as the Wiki describes, so its picture is expected to change.

## Known remaining issue (already in 2.7, not addressed here)

In Gekka no Kenshi 2, the picture is wrong for about 13 frames right after the load that follows a won round. **This is not caused by this change; 2.7 shows garbage at the same moment.** With 2.7 the old text tiles cover the picture. With this change the text tiles are gone, but the stage and broken sprite tiles are still visible. Under Universe BIOS the screen is black at that point. The cause is not found yet. If we find it, we will send a separate pull request.

![After a won round: 2.7 and patched](https://raw.githubusercontent.com/noa-system-project/OpenNCD-BIOS/9fadf0e7ff021948fcc14f5cab298a6ebc7f06a1/after-round-win.png)

This contribution is offered under the zlib License.

---

## 日本語

`$120000` にゲームが置くロード画面（hardware mode）を直します。幕末浪漫 月華の剣士・第二幕 月華の剣士で見つけました。

**直したこと**
1. 文字の tile（id 1）を byteswap せずに写していました。そのため、ロード画面の文字（「Bakumatsu Roman」「Now Loading」）の行が 2 行ずつ入れ替わっていました。Wiki の「Logo file」に *"Like the regular fix graphics format, but byteswapped."* とあります。
2. ロード画面の終わりに、借りていた tile とパレットを戻した後も、ゲームの文字の地図はロード画面のままでした。そのため、0.5 秒ほど古い tile が画面全体に見えていました。今は、戻す前に見える範囲（列 1〜38・行 2〜29）を tile `$FF` で埋めます。

**根拠**
- 1：Wiki に記述があります。
- 2：別の system ROM（Universe BIOS CD 3.3）で動かした時の、ロード直後の VRAM を、emulator の state で外から比べて決めました。system ROM のコードは、逆アセンブル・逆コンパイル・トレースしていません。この根拠で良いかの判断は、お任せします。

**確かめたこと**
- emulator：Geolith 0.5.1 と NeoCD core（どちらも libretro）。
- 月華の剣士 1・2：ロード画面が正しく出て、ロードの終わりは黒になります。
- ほかの 6 本：6,000 frame の画面と音が、2.7 と完全に同じです。
- 試していないもの：MAME、FinalBurn Neo、NeoRaine、Raine、龍虎の拳外伝。

**残っている問題（2.7 からある物で、この変更で起きた物ではありません）**
月華の剣士 2 で、勝利後のロードの直後に 13 frame ほど画面が崩れます。2.7 でも同じ瞬間にゴミが出ます。2.7 では古い文字の tile が画面を覆い、この変更の後は、文字の tile は消えますがステージとスプライトの崩れた絵が見えます。原因はまだ分かっていません。分かったら別の PR にします。

この変更は zlib ライセンスで提供します。

🤖 Generated with [Claude Code](https://claude.com/claude-code)
