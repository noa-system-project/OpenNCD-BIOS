# OpenNCD BIOS NoaCustom

[日本語版 README はこちら](README_ja.md)

![Loading screen of OpenNCD BIOS NoaCustom](assets/noa/loading.png)

## What is this?

A modified version of [OpenNCD BIOS](https://github.com/Imaha486/OpenNCD-BIOS), the system ROM ("BIOS") for emulated NEOGEO CD hardware, made by the NOA System project. Like the original, it is written from scratch and contains no SNK code or data ([docs/CLEANROOM.md](docs/CLEANROOM.md)). It is based on upstream 2.7 and is not a release of the upstream author.

## How it differs from the original OpenNCD BIOS

- The loading screen shows the NOA System logo and a gauge.
- Some games work better:
  - Bakumatsu Roman: Gekka no Kenshi 1 and 2: the lettering of the game's loading screens is no longer torn, and the loading screen no longer stays behind after the load.
  - The King of Fighters '96: the versus screen no longer stays black.
  - Ninja Combat: no longer stops with a bus error in the NeoCD libretro core.
  - NAM-1975: no longer stays on a black screen after the first load.
  - Music and sound effects no longer go missing after a load, depending on its timing.
- Boot waits less: in Geolith, the first sector is read about 2.5 seconds earlier.
- The text in the ROM reads `NoaCustom v1` and says it is a modified version.

Details: [CHANGELOG.md](CHANGELOG.md).

## Getting it

- Each release on the [Releases](../../releases) page has one zip with `openncd.bin` in it.
- It has been tried in the Geolith libretro core (hardware mode) and, for some of the changes, the NeoCD libretro core only.

## Licence and contact

- The code is under the [zlib License](LICENSE).
- The NOA System artwork in [assets/noa/](assets/noa/) (the logo, the gauge and the loading-screen picture) is **not** under the zlib License. Its terms are in [assets/noa/README.md](assets/noa/README.md); the release zip carries that file as `NOA_ARTWORK.md`. `openncd.bin` contains this artwork, so redistribute it only unchanged. Built after deleting `assets/noa/`, the BIOS shows the plain OpenNCD screen and is under the zlib License only.
- NEOGEO and NEOGEO CD are trademarks of SNK CORPORATION. This project is not affiliated with or endorsed by SNK.
- This repository contains no games, no disc images and no SNK ROMs.
- Please report problems with this version to the NOA System project, not to the upstream author.

## More

- [Upstream README (2.7)](https://github.com/Imaha486/OpenNCD-BIOS/blob/v2.7/README.md): which emulators it runs in, what is implemented, known limitations, and how to build it. The build works the same way here.
- [CHANGELOG.md](CHANGELOG.md): every change, with the details.
- [docs/CLEANROOM.md](docs/CLEANROOM.md), [docs/EMULATORS.md](docs/EMULATORS.md), [docs/TESTING.md](docs/TESTING.md): how it was written, how to set up each emulator, and the upstream test record.
- In this fork, pushing a tag such as `noacustom-v1` makes GitHub Actions build the BIOS and create a draft release with the zip.
