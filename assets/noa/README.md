# NOA System artwork for the loading screen

[日本語は下にあります](#ロード画面の-noa-system-の絵)

The files in this folder are the NOA System logo and loading gauge shown on the loading screen of OpenNCD BIOS NoaCustom:

- `noa-loading-soft.png`: the logo (96 x 64, 16 colours)
- `noa-gauge.png`: the parts of the gauge (8 x 8 each)
- `noa-gauge.csv`: which part goes in each of the 18 cells, for each of the 33 progress steps
- `noa-loading-soft-preview.png`: the whole screen as designed (three times the size), for reference
- `loading.png`: a screenshot of the loading screen (NoaCustom v1 in the Geolith core, twice the size), for the README

**This artwork is not covered by the zlib License of this repository.** Copyright (c) 2026 NOA System. It may be redistributed only as part of OpenNCD BIOS NoaCustom built from this repository, unchanged. All other rights are reserved.

The code that reads these files (`noa_logo.py`) and the rest of the BIOS stay under the zlib License.

**Making your own version:** delete this folder. The build then makes the plain OpenNCD loading screen, byte for byte the same as a build without the logo code. Please do not use the NOA System name or logo in a way that suggests your version comes from NOA System.

---

# ロード画面の NOA System の絵

この folder の file は、OpenNCD BIOS NoaCustom のロード画面に出す、NOA System のロゴとロードのゲージです。

- `noa-loading-soft.png`：ロゴ（96 × 64、16 色）
- `noa-gauge.png`：ゲージの部品（1 つ 8 × 8）
- `noa-gauge.csv`：進み具合の 33 段階ごとに、18 マスのそれぞれに置く部品
- `noa-loading-soft-preview.png`：画面全体のデザイン（3 倍の大きさ）。参考用
- `loading.png`：ロード画面の写真（NoaCustom v1 を Geolith の core で動かした物、2 倍の大きさ）。README 用

**この絵は、この repository の zlib License の対象ではありません。** Copyright (c) 2026 NOA System。この repository から build した OpenNCD BIOS NoaCustom の一部として、そのままの形でだけ配ってかまいません。それ以外の権利は留保します。

これらの file を読むコード（`noa_logo.py`）と、BIOS のほかの部分は、zlib License のままです。

**自分の版を作る時：** この folder を消してください。build は、ロゴの無い OpenNCD のロード画面を作ります（ロゴのコードが無い build と byte 単位で同じです）。あなたの版が NOA System から出ているように見える形で、NOA System の名前やロゴを使わないでください。
