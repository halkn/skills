# html-docs の上流

`skills/html-docs` が参考にしている skill と、確かめる対象・取り込むかを決める基準。確かめ方と取り込みの手順は `.claude/skills/skill-development/SKILL.md` の「上流の取り込み」にある。

## figure-docs（参考にする）

- リポジトリ: <https://github.com/u-ichi/agent-plugins>（`main`。MIT。著作権表示は `skills/html-docs/LICENSES/figure-docs-MIT.txt`、事業の図の分類の出所の FT Visual Vocabulary は `LICENSES/FT-Visual-Vocabulary.txt`）
- 最後に目を通したコミット: `6f54f4f1bc8f4749dc141b7427643454ab5b228d`
- 追うパス:
  - `LICENSE`
  - `plugins/figure-docs/skills/figure-docs/SKILL.md`
  - `plugins/figure-docs/skills/figure-docs/references/business.html`
  - `plugins/figure-docs/skills/figure-docs/references/dev.html`
- 写して同期しない。`references/figure-choice.md`・`patterns-business.md`・`patterns-dev.md` は、figure-docs から HTML 資料に使う部分を html-docs の言葉で移したものである

参考にしている点:

- `SKILL.md` の「基本の進め方」「図・表・文章の使い分け」「図の形を選ぶ手順」「どの図にも守ること」「言葉のそろえ方と読み手への配慮」「事業の図の分類」「数値のある図のルール」「開発の図の分類とルール」「出す前に確かめる」。`references/figure-choice.md` に移した
- `references/business.html` と `references/dev.html` の図の一覧（名前・形・使う場面）。SVG を除いて `references/patterns-business.md`・`patterns-dev.md` に移した

採らない点:

- チャットの返信向けの決まり（`SKILL.md` の「説明の返信」など）。html-docs は HTML のページを作る
- 描画ツールの選び方と折りたたみの決まり。html-docs は SVG を HTML に埋め込む形に決めている
- 見本の SVG と `scripts/` の検査。配色・埋め込み・表示の確認は html-docs の `SKILL.md` と check.js で決める

## Fluent 2（参考にする）

- リポジトリ: <https://github.com/microsoft/fluentui>（`master`。MIT。著作権表示は `skills/html-docs/LICENSES/fluentui-MIT.txt`）
- 最後に目を通したコミット: `f46aa451a1c809eb3fd22a23437500d23c96abd7`（値は npm の `@fluentui/react-theme` 9.2.3 から取った）
- 追うパス:
  - `LICENSE`
  - `packages/tokens/src/alias/lightColor.ts`
  - `packages/tokens/src/alias/darkColor.ts`
  - `packages/tokens/src/global/borderRadius.ts`
  - `packages/tokens/src/global/spacings.ts`
- 写して同期しない。`assets/base.css` は、Fluent 2 の web のテーマから資料に要る色・角丸・影・余白だけを選んだものである

参考にしている点:

- 色: 背景・文字・線（`colorNeutral*`）、強調（`colorBrand*`）、状態（`colorStatusSuccess*`・`Warning*`・`Danger*` の Foreground1 と Background1）。ページの背景はダークで `colorNeutralBackground2` を使う
- 角丸（Medium・Large）、影（shadow4）、余白の段階

採らない点:

- 文字の大きさ・行高・書体。欧文の UI 向けの値で和文の資料には詰まりすぎるので、デジタル庁デザインシステムの値を使う
- 状態の枠線の色（`colorStatus*Border1`）。ライトで背景との差が 3:1 に届かないので、線には Foreground1 を使う
- React のコンポーネントとそのスタイル。資料は1ファイルの HTML にする
