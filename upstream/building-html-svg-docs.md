# building-html-svg-docs の上流

`skills/building-html-svg-docs` が参考にしている skill と、確かめる対象・取り込むかを決める基準。確かめ方と取り込みの手順は `.claude/skills/skill-development/SKILL.md` の「上流の取り込み」にある。

## figure-docs（参考にする）

- リポジトリ: <https://github.com/u-ichi/agent-plugins>（`main`。MIT。著作権表示は `skills/building-html-svg-docs/LICENSES/figure-docs-MIT.txt`、事業の図の分類の出所の FT Visual Vocabulary は `LICENSES/FT-Visual-Vocabulary.txt`）
- 最後に目を通したコミット: `6f54f4f1bc8f4749dc141b7427643454ab5b228d`
- 追うパス:
  - `LICENSE`
  - `plugins/figure-docs/skills/figure-docs/SKILL.md`
  - `plugins/figure-docs/skills/figure-docs/references/business.html`
  - `plugins/figure-docs/skills/figure-docs/references/dev.html`
- 写して同期しない。`references/figure-choice.md`・`patterns-business.md`・`patterns-dev.md` は、figure-docs から HTML 資料に使う部分を building-html-svg-docs の言葉で移したものである

参考にしている点:

- `SKILL.md` の「基本の進め方」「図・表・文章の使い分け」「図の形を選ぶ手順」「どの図にも守ること」「言葉のそろえ方と読み手への配慮」「事業の図の分類」「数値のある図のルール」「開発の図の分類とルール」「出す前に確かめる」。`references/figure-choice.md` に移した
- `references/business.html` と `references/dev.html` の図の一覧（名前・形・使う場面）。SVG を除いて `references/patterns-business.md`・`patterns-dev.md` に移した

採らない点:

- チャットの返信向けの決まり（`SKILL.md` の「説明の返信」など）。building-html-svg-docs は HTML のページを作る
- 描画ツールの選び方と折りたたみの決まり。building-html-svg-docs は SVG を HTML に埋め込む形に決めている
- 見本の SVG と `scripts/` の検査。配色・埋め込み・表示の確認は building-html-svg-docs の `SKILL.md` と check.js で決める
