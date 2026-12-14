# OpenNCD BIOS

> **OpenNCD BIOS NoaCustom：NOA System のプロジェクトが手を入れた、OpenNCD BIOS の改変版です。** オリジナルの配布物ではありません。
> 上流：[Imaha486/OpenNCD-BIOS](https://github.com/Imaha486/OpenNCD-BIOS)。これは NoaCustom v1 で、上流の 2.7 が元です。
>
> 上流の 2.7 からの変更（[CHANGELOG.md](CHANGELOG.md)）：
> - ゲームが `$120000` に用意するロード画面（hardware mode）：文字の tile（id 1）を byte を入れ替えて写し、文字の地図の block（id 3・4）を描き、ロードが終わる時にロードの前の文字の地図に戻します。
> - 忍者コンバット：`SYSTEM_IO` の CD-DA の確かめで、`d0` の上の word を 0 のままにします。
> - NAM-1975：起動の logo をゲームに渡しません（USER request 1 なし）。
> - 音：音のプログラムを読み込む間、音の CPU を reset に保持し、ロードの最後の再起動で走らせます。ロードの時間しだいで音楽や効果音が出なくなる事が無くなります。
> - 起動：音の sample の memory を約 4 倍速く埋め、ドライブの回転待ちと重ねます。最初の sector を読むのが約 2.5 秒早くなります。
> - ロード画面（BIOS が自分で描く時）：NOA System のロゴとゲージを出します。[assets/noa/](assets/noa/) の絵は zlib License の対象**外**です。その folder を消すと、元の OpenNCD の画面で build できます。
> - build の workflow は、`noacustom-v*` の tag で draft の Release を作ります。
>
> **NOA System での使い方：** Release ごとに zip が 1 つ（`OpenNCD_BIOS_NoaCustom_v<N>.zip`）あります。中の `openncd.bin` を、名前を変えずに NOA の `Library/Firmware/` に置いてください。
> **今は NOA の開発版の build で試すためだけの物です。** 今の NOA は、`openncd.bin` を開発版の build でだけ（試しの BIOS として）受けます。NOA の更新でこの版を受けるまでは、普通の build では上流の OpenNCD BIOS 2.1（`openncd-2.1.bin`）か Universe BIOS CD 3.3 が要ります。
>
> この版の不具合は、上流の作者ではなく NOA System のプロジェクトへ知らせてください。

**エミュレータ用**に、ゼロから書き起こした NEOGEO CD 互換システム ROM（BIOS）です。

[English README](README.md)

![OpenNCD BIOS NoaCustom のロード画面](assets/noa/loading.png)

NoaCustom は、ロードの間に NOA System のロゴとゲージを出します。`assets/noa/` を消してビルドすると、元の OpenNCD の画面（[写真](screenshots/loading.png)）になります。

出回っている NEOGEO CD の「互換 BIOS」の多くは、本体からダンプした ROM に数バイトのパッチを当てただけのものです。OpenNCD BIOS はそうではなく、命令も数表もすべてこのプロジェクトのために書いた、または生成したものです。SNK のコードやデータは含みません。どう作ったか、どうやって自分で確かめられるかは [docs/CLEANROOM.md](docs/CLEANROOM.md) にまとめています。

対象はエミュレータだけです。実機で動かしたことはありません。

## 対応状況

バージョン 2.7。同じ 512KB のイメージが 2 種類のエミュレータで動き、どちらのモードで動くかは自動で判定します。

| エミュレータ | モード | 結果 |
|---|---|---|
| MAME 0.264（`neocdz`） | BIOS が CD 回路を直接操作 | テスト 7 本すべて起動・プレイ可 |
| NeoCD libretro コア（RetroArch） | BIOS が CD 回路を直接操作 | 7 本すべて起動、うち 4 本を本編まで確認 |
| NeoRaine 1.4.3 | エミュレータが読み込みを代行 | テスト 7 本すべて起動・プレイ可 |
| Raine 0.98 | エミュレータが読み込みを代行 | 7 本中 6 本の起動を確認。デモとスタートボタンまで（検証記録を参照） |
| FinalBurn Neo | BIOS が CD 回路を直接操作 | **未検証**。FBNeo は CRC が既知の BIOS しか読み込みません |
| 実機 | | **非対応・未確認** |

テストした 7 本は、ビューポイント、ザ・キング・オブ・ファイターズ'94、フライングパワーディスク、クイズ キング・オブ・ファイターズ、ティンクルスタースプライツ、真説サムライスピリッツ 武士道烈伝、ART OF FIGHTING 龍虎の拳 外伝です。それ以外は試しておらず、どれも最終面までは遊んでいません。各欄の「プレイ可」が何を指すか、CD-DA をどう確かめたかは [docs/TESTING.md](docs/TESTING.md) を見てください。

**NoaCustom v1：** 上の表は上流の 2.7 の試験の記録です。NoaCustom v1 は、NOA System（Geolith と NeoCD の libretro コア）でしか試していません。

## 入手と使い方

[Releases](../../releases) から zip `OpenNCD_BIOS_NoaCustom_v<N>.zip` をダウンロードするか、下の手順で自分でビルドします。zip に入っている BIOS は `openncd.bin` の 1 つです。

- **NOA System**: `openncd.bin` を、名前を変えずに `Library/Firmware/` に置きます。今は NOA の開発版の build で試すためだけの物です（上の囲みを見てください）。
- **ほかのエミュレータ**: `neocd.bin` に名前を変えて使います。NoaCustom は NOA System でしか試していません。

エミュレータごとの設定は [docs/EMULATORS.md](docs/EMULATORS.md) にあります。要点だけ書くと:

- **MAME**: `roms/neocdz/neocd.bin` として置きます。チェックサムの警告が出ますがそのまま動きます。MAME は `000-lo.lo` も要求しますが、このプロジェクトでは提供しません。
- **RetroArch（NeoCD コア）**: `system/neocd/` に置き、コアオプションで選びます。
- **NeoRaine / Raine**: NeoCD の BIOS として指定します。

zip には `neocd_blank.bin`（ロード画面が真っ黒の版）と、ビッグエンディアン版は入っていません。要るときは自分でビルドする（真っ黒の版は `python3 build.py --blank`）か、[上流の Releases](https://github.com/Imaha486/OpenNCD-BIOS/releases) を使ってください。

上の画像の NOA System のロード画面が出れば、この BIOS で動いています。

このリポジトリにはゲーム、ディスクイメージ、SNK の ROM は含まれません。入手方法の案内もしません。

## ビルド

Python 3 と、GNU binutils の m68k 版が必要です。

```sh
sudo apt install binutils-m68k-linux-gnu    # Debian / Ubuntu
python3 build.py                            # または make
python3 build.py --blank                    # ロード画面が真っ黒な版
```

`out/` に 2 つのファイルができます。

- `neocd.bin`: バイトスワップ形式。エミュレータが読む形式です
- `neocd_be.bin`: 同じ内容のビッグエンディアン版。逆アセンブラで読むときに使います

ビルド結果は毎回同じになります。この fork では、`noacustom-v1` のようなタグを push すると、GitHub Actions がビルドして、zip を付けた draft の Release を作ります。

| ファイル | 内容 |
|---|---|
| `src/bios.s` | ベクタ、ジャンプテーブル、システムコール、メモリーカード、文字出力、ロード画面 |
| `src/cdsys.s` | ドライブ命令、セクタ読み込み、ISO 9660、IPL.TXT、ファイル転送、CD-DA |
| `tables.py` | ゲームが ROM から直接読む方向・距離・正弦・乱数の表を生成 |
| `font.py` | 手描きの 5x7 フォントと進捗バーのタイル |
| `build.py` | アセンブル、表とフォントの配置、固定番地の検査、2 形式の出力 |
| `tools/similarity_check.py` | 手元の参照 ROM とビルド結果を比較 |
| `tests/` | 自己テスト用ディスク（40 本のロードリストとメモリーカードの読み書き） |

## 実装済みの機能

- ディスクからの起動: ISO 9660 のルートディレクトリ、`IPL.TXT`、PRG / FIX / SPR / Z80 / PCM / PAT の読み込み
- `BIOSF_LOADFILE`、`BIOSF_LOADFILEX`、`BIOSF_UPLOAD`、`BIOSF_CDDACMD`、`BIOSF_VIDEOEN`、`BIOSF_RESETGAME`、`BIOSF_CDPLAYER`、`$C00576` のサウンドコマンド送出
- `SYSTEM_INT1`、`SYSTEM_INT2`、`SYSTEM_RETURN`、`SYSTEM_IO`、`CREDIT_CHECK`、`CREDIT_DOWN`
- 内蔵バックアップ RAM に対する `CARD` と `CARD_ERROR`、`FIX_CLEAR`、`LSP_1st`、`MESS_OUT`、`CONTROLLER_SETUP`
- 独自のファイルローダーを持つゲーム向けのセクタ供給（`$10F472` の要求キュー、`$111204` のセクタバッファ）
- CD-DA のループ再生と 1 回再生（BIOS コール方式と、Z80 RAM に命令を置く方式の両方）
- `$C02000`、`$C03000`、`$C04000`、`$C04200` の数表
- 独自のロード画面と例外画面

## 既知の制限

- 起動ロゴと CD プレーヤー画面はありません。ゲームの「EXIT」はディスクの再起動になります。
- 家庭用モード固定です。MVS モード、クレジット、カレンダーはありません。
- ファイルのロード中は CD-DA が止まります。
- `MESS_OUT` のコマンド 8 と 9（8x16 文字）は、仕様の記述が曖昧な部分を推定で実装しています。
- 乱数表が独自なので、乱数の出方は純正 ROM と一致しません。
- 純正 BIOS が RAM（`$10F570`）に持つトラック一覧は作っていません。ディスクの目次をそこから読むゲームにはゼロが見えます。
- `$10FEDF` に入れる本体種別は 1（トップローディング機）です。ゲーム側ローダーが要求したセクタを BIOS 自身が転送先へ振り分ける、CDZ 専用の読み込み方式は実装していません。
- システムのフォントを使って自前のロード画面やエラー画面を描くゲームでは、このプロジェクトのフォントが使われます。タイルの並びが純正と違うため、表示は純正と一致しません。武士道烈伝では「LOADING」と動かないバーが出ます。
- CD-DA コマンドの 3 と 6 は資料によって説明が食い違っています。この BIOS では 2 と 6 が一時停止、3 と 7 が再開です。

## コントリビュート

エミュレータ名、そのバージョン、ゲーム名を添えた不具合報告を歓迎します。コードを送る前に [CONTRIBUTING.md](CONTRIBUTING.md) を読んでください。純正 BIOS の逆アセンブルに由来する変更は受け付けられません。

## 権利表記

OpenNCD BIOS は [zlib ライセンス](LICENSE) で公開しています。`neocd.bin` をエミュレータに同梱するとき、表示を添える必要はありません。改変版を配布する場合は、改変版であることを明示し、オリジナルと偽らないでください。

**OpenNCD BIOS NoaCustom：** [assets/noa/](assets/noa/) の NOA System の絵（ロゴ、ゲージ、ロード画面の写真）は、zlib ライセンスの対象**外**です。条件は [assets/noa/README.md](assets/noa/README.md) にあり、Release の zip には `NOA_ARTWORK.md` の名前で入っています。NoaCustom の `openncd.bin` にはこの絵が入っているので、その条件のとおり、変えない形でだけ配ってください。コードと、`assets/noa/` を消してビルドした物は zlib ライセンスのままで、上の段落はそちらに当てはまります。

バージョン 2.0 までは MIT ライセンスで公開しており、それらの版には引き続き MIT ライセンスが適用されます。

NEOGEO および NEOGEO CD は株式会社 SNK の商標です。このプロジェクトは SNK と関係がなく、承認も受けていません。名称は互換対象を示すためだけに使っています。

これは法的助言ではありません。この ROM を製品に組み込んで再配布する場合は、専門家に確認してください。

## 参考にした公開情報

- [NeoGeo Development Wiki](https://wiki.neogeodev.org/)
- [MAME](https://github.com/mamedev/mame)（`neogeocd.cpp`、`megacdcd.cpp`）
- [FinalBurn Neo](https://github.com/finalburnneo/FBNeo)（`neo_run.cpp`）
- [NeoCD libretro コア](https://github.com/libretro/neocd_libretro)
- [Raine](https://github.com/zelurker/raine)
