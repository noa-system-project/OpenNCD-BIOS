# OpenNCD BIOS NoaCustom

[English README](README.md)

![OpenNCD BIOS NoaCustom のロード画面](assets/noa/loading.png)

## これは何？

NEOGEO CD のエミュレータ用のシステム ROM（BIOS）「[OpenNCD BIOS](https://github.com/Imaha486/OpenNCD-BIOS)」を、NOA System のプロジェクトが手直しした版です。元の OpenNCD BIOS と同じく一から書かれた物で、SNK のコードやデータは含みません（[docs/CLEANROOM.md](docs/CLEANROOM.md)）。上流の 2.7 が元で、上流の作者の配布物ではありません。

## 元の OpenNCD BIOS との違い

- ロード画面に NOA System のロゴとゲージが出ます。
- いくつかのゲームの不具合を直しました。
  - 幕末浪漫 月華の剣士 1・2：ゲームのロード画面の文字が崩れなくなり、ロードの後にロード画面が残らなくなりました。
  - ザ・キング・オブ・ファイターズ '96：対戦の前の画面（versus）が黒いままになりません。
  - 忍者コンバット：NeoCD の libretro コアで、bus error で止まらなくなりました。
  - NAM-1975：最初のロードの後、黒い画面のままになりません。
  - ロードの間合いによって、音楽や効果音が鳴らなくなる事が無くなりました。
- 起動の待ちを短くしました：Geolith で、最初の sector を読み始めるのが約 2.5 秒早くなります。
- ROM の中の名前が `NoaCustom v1` になり、改変版であると書いてあります。

細かい内容は [CHANGELOG.md](CHANGELOG.md) にあります。

## 入手

- [Releases](../../releases) の版ごとに zip が 1 つあり、中に `openncd.bin` が入っています。
- 試したのは、Geolith の libretro コア（hardware mode）と、変更の一部は NeoCD の libretro コアだけです。

## 権利・問い合わせ

- コードは [zlib ライセンス](LICENSE) です。
- [assets/noa/](assets/noa/) の NOA System の絵（ロゴ、ゲージ、ロード画面の写真）は、zlib ライセンスの対象**外**です。条件は [assets/noa/README.md](assets/noa/README.md) にあり、Release の zip には `NOA_ARTWORK.md` の名前で入っています。`openncd.bin` にはこの絵が入っているので、変えない形でだけ配ってください。`assets/noa/` を消してビルドすると元の OpenNCD の画面になり、zlib ライセンスだけになります。
- NEOGEO および NEOGEO CD は株式会社 SNK の商標です。このプロジェクトは SNK と関係がなく、承認も受けていません。
- このリポジトリには、ゲーム、ディスクイメージ、SNK の ROM は含まれません。
- この版の不具合は、上流の作者ではなく NOA System のプロジェクトへ知らせてください。

## もっと詳しく

- [上流の README（2.7）](https://github.com/Imaha486/OpenNCD-BIOS/blob/v2.7/README_ja.md)：動くエミュレータ、実装済みの機能、既知の制限、ビルドの仕方。ビルドはこの fork でも同じです。
- [CHANGELOG.md](CHANGELOG.md)：すべての変更と、その詳しい内容。
- [docs/CLEANROOM.md](docs/CLEANROOM.md)、[docs/EMULATORS.md](docs/EMULATORS.md)、[docs/TESTING.md](docs/TESTING.md)：どう書いたか、エミュレータごとの設定、上流の検証記録。
- この fork では、`noacustom-v1` のようなタグを push すると、GitHub Actions がビルドして、zip を付けた draft の Release を作ります。
