# OpenNCD BIOS

> **OpenNCD BIOS NoaCustom: a modified version of OpenNCD BIOS, maintained by the NOA System project.** It is not the original release.
> Upstream: [Imaha486/OpenNCD-BIOS](https://github.com/Imaha486/OpenNCD-BIOS). This is NoaCustom v1, based on upstream 2.7.
>
> Changes from upstream 2.7 (see [CHANGELOG.md](CHANGELOG.md)):
> - Loading screens that a game brings along at `$120000` (hardware mode): the text tiles (id 1) are copied byteswapped, the text map blocks (ids 3 and 4) are drawn, and the text map the game had before the load is put back when the load ends.
> - Ninja Combat: `SYSTEM_IO` keeps the upper word of `d0` clear in its CD-DA poll.
> - NAM-1975: the boot logo is not handed to the game (no USER request 1).
> - Sound: the sound CPU is held in reset while a sound program loads, until the restart at the end of the load. Music and sound effects no longer go missing after a load, depending on its timing.
> - Boot: the sample memory is cleared about four times faster, while the drive spins up. The first sector is read about 2.5 seconds earlier.
> - Loading screen (when the BIOS draws it itself): the NOA System logo and a gauge. The artwork in [assets/noa/](assets/noa/) is **not** under the zlib License; delete that folder to build the plain OpenNCD screen.
> - The build workflow creates draft releases for `noacustom-v*` tags.
>
> **Using it with NOA System:** each release has one zip, `OpenNCD_BIOS_NoaCustom_v<N>.zip`. Put the `openncd.bin` in it into NOA's `Library/Firmware/` without renaming it.
> **For now this is for trying it out in NOA developer builds only.** Current NOA accepts `openncd.bin` only in its developer builds (as a trial BIOS). Regular builds still need upstream OpenNCD BIOS 2.1 (`openncd-2.1.bin`) or Universe BIOS CD 3.3 until a NOA update accepts this version.
>
> Please report problems with this version to the NOA System project, not to the upstream author.

An original, clean-room replacement system ROM ("BIOS") for **emulated** NEOGEO CD hardware.

[日本語版 README はこちら](README_ja.md)

![Loading screen of OpenNCD BIOS NoaCustom](assets/noa/loading.png)

NoaCustom shows the NOA System logo and a gauge while it loads. Built without `assets/noa/`, it shows the plain OpenNCD screen ([screenshot](screenshots/loading.png)).

Most "compatible" NEOGEO CD BIOS images in circulation are dumps of the original ROM with a few bytes patched. OpenNCD BIOS is not one of them: every instruction and every table in it was written or generated for this project. It contains no SNK code or data. See [docs/CLEANROOM.md](docs/CLEANROOM.md) for how that was done and how to check it yourself.

It is meant for emulators only. It has never been run on a real console.

## Status

Version 2.7. The same 512 KB image works in two kinds of emulator and picks the right mode by itself:

| Emulator | Mode | Result |
|---|---|---|
| MAME 0.264 (`neocdz`) | BIOS drives the CD hardware itself | 7 of 7 test games boot and play |
| NeoCD libretro core (RetroArch) | BIOS drives the CD hardware itself | 7 of 7 test games boot; 4 played in depth |
| NeoRaine 1.4.3 | Emulator loads files, BIOS provides services | 7 of 7 test games boot and play |
| Raine 0.98 | Emulator loads files, BIOS provides services | 6 of 7 test games boot; attract mode and start button only (see the test record) |
| FinalBurn Neo | BIOS drives the CD hardware itself | **Untested.** FBNeo only accepts BIOS files with known CRCs |
| Real hardware | | **Not supported, never tried** |

The seven test games are Viewpoint, The King of Fighters '94, Flying Power Disc (Windjammers), Quiz King of Fighters, Twinkle Star Sprites, Shinsetsu Samurai Spirits Bushidou Retsuden (Samurai Shodown RPG) and Art of Fighting 3. Nothing else has been tried, and none of them was played to the end. Details, including what "play" means for each cell and how CD audio was checked, are in [docs/TESTING.md](docs/TESTING.md).

**NoaCustom v1:** the table above is the test record of upstream 2.7. NoaCustom v1 has been tried only in NOA System, with its Geolith and NeoCD libretro cores.

## Getting it

Download the zip `OpenNCD_BIOS_NoaCustom_v<N>.zip` from the [Releases](../../releases) page, or build it yourself (below). The BIOS in the zip is one file, `openncd.bin`.

- **NOA System**: put `openncd.bin` into `Library/Firmware/` without renaming it. For now this is for NOA developer builds only (see the box at the top).
- **Other emulators**: rename it to `neocd.bin`. NoaCustom has been tried only in NOA System.

Setup for each emulator is in [docs/EMULATORS.md](docs/EMULATORS.md); in short:

- **MAME**: put it at `roms/neocdz/neocd.bin`. MAME warns about the checksum and runs anyway. MAME also wants `000-lo.lo`, which this project does not provide.
- **RetroArch (NeoCD core)**: put it in `system/neocd/` and select it in the core options.
- **NeoRaine / Raine**: select it as the NeoCD BIOS.

The zip has no `neocd_blank.bin` (a plain black loading screen) and no big-endian image. To get them, build them yourself (`python3 build.py --blank` for the black one) or use the [upstream releases](https://github.com/Imaha486/OpenNCD-BIOS/releases).

You know it is running when you see the NOA System loading screen shown above.

This repository contains no games, no disc images and no SNK ROMs, and it will not help you obtain them.

## Building

You need Python 3 and the m68k build of GNU binutils.

```sh
sudo apt install binutils-m68k-linux-gnu    # Debian / Ubuntu
python3 build.py                            # or: make
python3 build.py --blank                    # variant with a black loading screen
```

This writes two files to `out/`:

- `neocd.bin`: byte-swapped word order, the format emulators expect
- `neocd_be.bin`: the same image in plain big-endian order, for reading in a disassembler

The build is deterministic. In this fork, pushing a tag such as `noacustom-v1` makes GitHub Actions build the image and create a draft release with the zip.

| File | Contents |
|---|---|
| `src/bios.s` | Vectors, jump table, system calls, memory card, text output, loading screen |
| `src/cdsys.s` | Drive commands, sector reading, ISO 9660, IPL.TXT, file transfer, CD audio |
| `tables.py` | Generates the direction, distance, sine and random tables games read from ROM |
| `font.py` | The hand-drawn 5x7 font and progress bar tiles |
| `build.py` | Assembles, places tables and font, checks fixed addresses, writes both images |
| `tools/similarity_check.py` | Compares a build against a reference ROM you supply |
| `tests/` | Self-test disc: a 40-file load list and memory card round trips |

## What is implemented

- Boot from disc: ISO 9660 root directory, `IPL.TXT`, loading of PRG, FIX, SPR, Z80, PCM and PAT files
- `BIOSF_LOADFILE`, `BIOSF_LOADFILEX`, `BIOSF_UPLOAD`, `BIOSF_CDDACMD`, `BIOSF_VIDEOEN`, `BIOSF_RESETGAME`, `BIOSF_CDPLAYER`, and the sound command call at `$C00576`
- `SYSTEM_INT1`, `SYSTEM_INT2`, `SYSTEM_RETURN`, `SYSTEM_IO`, `CREDIT_CHECK`, `CREDIT_DOWN`
- `CARD` and `CARD_ERROR` on the internal backup RAM, `FIX_CLEAR`, `LSP_1st`, `MESS_OUT`, `CONTROLLER_SETUP`
- The sector service used by games that bring their own file loader (request queue at `$10F472`, sector buffer at `$111204`)
- CD audio with looping and play-once, by BIOS call or by the command pair games leave in Z80 RAM
- The ROM data tables at `$C02000`, `$C03000`, `$C04000` and `$C04200`
- Its own loading screen and exception screen

## Known limitations

- No boot logo and no CD player screen. "Exit" in a game restarts the disc.
- Home console mode only: no MVS mode, credits or calendar.
- CD audio stops while files are loading.
- `MESS_OUT` commands 8 and 9 (8x16 text) are implemented from an ambiguous description.
- The random table is original, so random sequences differ from the original ROM.
- The track list a real BIOS keeps in RAM (`$10F570`) is not filled in, so a game that reads the disc's table of contents from there sees zeroes.
- The console type reported in `$10FEDF` is 1 (top loader). The CDZ-only way of loading, where the system itself distributes sectors a game's own loader asked for, is not implemented.
- A game that draws its own loading or error screen with the system font gets this project's font, whose tile layout is not the original one. Samurai Shodown RPG shows "LOADING" and a bar that does not move.
- CD audio commands 3 and 6 are documented differently by different sources. Here 2 and 6 pause and 3 and 7 resume.

## Contributing

Bug reports with the emulator, its version and the game are welcome. Before sending code, read [CONTRIBUTING.md](CONTRIBUTING.md): contributions derived from disassembling an original BIOS cannot be accepted.

## Legal

OpenNCD BIOS is released under the [zlib License](LICENSE). You may bundle `neocd.bin` with an emulator without adding any notice. If you distribute a modified version, mark it clearly as modified and do not present it as the original.

**OpenNCD BIOS NoaCustom:** the NOA System artwork in [assets/noa/](assets/noa/) (the logo, the gauge and the loading-screen picture) is **not** under the zlib License. Its terms are in [assets/noa/README.md](assets/noa/README.md); the release zip carries that file as `NOA_ARTWORK.md`. The `openncd.bin` of NoaCustom contains this artwork, so redistribute it only unchanged, as those terms say. The code, and a build made after deleting `assets/noa/`, stay under the zlib License, and the paragraph above applies to them.

Versions up to and including 2.0 were released under the MIT License, which still applies to those versions.

NEOGEO and NEOGEO CD are trademarks of SNK CORPORATION. This project is not affiliated with or endorsed by SNK. The names are used only to say what the software is compatible with.

This is not legal advice. If you plan to redistribute this ROM as part of a product, ask a lawyer.

## References

- [NeoGeo Development Wiki](https://wiki.neogeodev.org/)
- [MAME](https://github.com/mamedev/mame) (`neogeocd.cpp`, `megacdcd.cpp`)
- [FinalBurn Neo](https://github.com/finalburnneo/FBNeo) (`neo_run.cpp`)
- [NeoCD libretro core](https://github.com/libretro/neocd_libretro)
- [Raine](https://github.com/zelurker/raine)
