**This builds on #1** (the same loading screen code). Its first two commits are those of #1; the new commit is the last one. Please look at #1 first. If #1 is merged, I can rebase this onto `main`.

In The King of Fighters '96 the versus screen shown while a match loads stays black: only a white bar is drawn. With Universe BIOS CD 3.3 it shows both teams, "NOW LOADING" and animated flames.

![KOF96 versus loading screen: 2.7, patched, Universe BIOS](https://raw.githubusercontent.com/noa-system-project/OpenNCD-BIOS/6b95c1e7c700929b9a9dd98a9edf10440adfc732/kof96-versus-loading.png)

(Geolith 0.5.1. Left and middle continue from the same save state with the same input; the right one is another run, so the opponent differs.)

## What was wrong

The loading screen data this game leaves at `$120000` has flags `$0002`, one id 1 (text tiles), ten id 2 (palettes), five **id 3** and one **id 4**. 2.7 only uses ids 1 and 2, and it also refuses this id 1: its text tiles are `$A000` bytes, more than the `$6000` bytes that the save area holds.

## Changes (`src/cdsys.s`, last commit)

- **id 3** = `{ VRAM address.w, width.w, height.w, tiles row by row }`: a block of the text map. It is drawn with `VRAM_MOD = 32` (one row of the map at a time).
- **id 4** = `{ VRAM address.w, width.w, height.w, frames.w, time.w, frames of width × height tiles }`: an animated block of the text map. The next frame is shown every `time` 75ths of a second. It does not run when flag bit 2 is set ("no animation").
  - Interrupts are off while the BIOS loads, so the video frames are counted in the progress callback (once per sector) from the raster line counter (`REG_LSPCMODE` >> 7): when it is lower than at the last call, a new frame has begun. Frames spent seeking are not counted.
- **Text tiles larger than the save area** are put in but not kept, so they are not put back after the load. The watchdog is served during this long copy: without it, the console was reset in the middle of the load.
  - This game puts its own text tiles back after the load: the text tiles during the following match are identical to those of a build that refuses the block (as 2.7 and #1 do) and so never touches them.
  - A game that relied on the restore and had more than `$6000` bytes of tiles would see the loading screen tiles after the load. I did not find space for a larger save area.
- New variables at `$11C006`-`$11C00F` (after `GS_PALSAVE`). I only checked KOF96 for other uses of this RAM: there it is zero under both 2.7 and Universe BIOS.

## Where the information came from

- NeoGeo Development Wiki, [Logo file](https://wiki.neogeodev.org/index.php?title=Logo_file): the ids ("3: Tile map", "4: Animation map") and the flag bits. It does not describe the data formats.
- The formats come from this game's data at `$120000` and from the text map that Universe BIOS CD 3.3 draws for it, compared from the outside in emulator save states.
  - id 3: all four blocks that are not covered by the animated block match the map word for word (60, 36, 224 and 224 entries).
  - id 4: under Universe BIOS the block changes to the next of its 8 frames every 4 video frames. The `time` field is 5, and 5/75 s = 4/60 s. **The unit is a guess from this one game**; "time − 1 frames" would also give 4.
- No system ROM code was disassembled, decompiled or traced. Please judge whether these sources are acceptable for the project.

## Testing

- `python3 build.py` and `python3 build.py --blank` pass.
- KOF96 (Geolith 0.5.1 and the NeoCD libretro core): the versus screen appears and the match starts after the load. The flames change every 4 frames (measured frame by frame in Geolith), as under Universe BIOS.
- 11 games, 6,000 frames each from boot with a fixed input script, in both cores, compared with #1:
  - Flying Power Disc, Joy Joy Kid, Last Resort, NAM-1975, Ninja Combat, Rally Chase, Top Hunter, Viewpoint: every frame's picture and sound hash is identical.
  - Gekka no Kenshi 1 and 2 (loading screen data with ids 1 and 2 only): the timing shifts slightly, because the progress callback now also checks for an id 4 block. The screens are the same; only the line where a picture change starts and the blinking phase move (checked by eye).
  - KOF96: changed as described.
- Not tested: MAME, FinalBurn Neo, NeoRaine, Raine. No other game with ids 3 or 4 tested.

This contribution is offered under the zlib License.

---

## 日本語

**#1 の上に積んだ PR です**（同じロード画面の処理を触るため）。最初の 2 commit は #1 と同じで、新しいのは最後の 1 つです。#1 を先に見てください。#1 が merge されたら、`main` の上に載せ直せます。

KOF96 の、試合のロード中の VS の画面が黒いままでした（白い bar だけ）。Universe BIOS CD 3.3 では、両チームの顔・「NOW LOADING」・炎の animation が出ます。

- 原因：このゲームの `$120000` のデータには、id 3（文字の地図）が 5 つと id 4（animation）が 1 つあります。2.7 は id 1・2 しか扱いません。さらに id 1 が `$A000` byte で、保存の場所（`$6000` byte）より大きいので、id 1 も無視されていました。
- 直したこと：id 3 と id 4 を描きます。id 4 は `time` の 1/75 秒ごとに次のコマへ進めます（flag の bit 2 で止める）。ロード中は割り込みが止まっているので、frame は走査線の番号から数えます。保存の場所に入らない id 1 は、写すだけで戻しません。長い写しの間は watchdog に書きます。このゲームは、ロードの後に自分で tile を入れ直します。
- 根拠：Wiki の Logo file（id と flag）。データの形は、このゲームのデータと、Universe BIOS CD 3.3 が描く地図を、emulator の state で外から比べて決めました。id 4 の時間の単位は、このゲーム 1 本から推した物です。system ROM のコードは見ていません。この根拠で良いかの判断は、お任せします。
- 確かめたこと：KOF96 は、両方の core で VS の画面が出て、試合が始まります。炎は 4 frame ごとに変わります（Universe BIOS と同じ）。ほかの 8 本は、#1 と全 frame が同じでした。月華の剣士 1・2 は、時間が少しずれるだけで、画面は同じでした。

この変更は zlib ライセンスで提供します。

🤖 Generated with [Claude Code](https://claude.com/claude-code)
