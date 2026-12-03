# git-flow の上流

`skills/git-flow` が参考にしている skill と、確かめる対象・取り込むかを決める基準。確かめ方と取り込みの手順は `.claude/skills/skill-development/SKILL.md` の「上流の取り込み」にある。

## pstack（参考にする）

- リポジトリ: <https://github.com/cursor/plugins>（`main`。pstack は MIT。著作権表示は `skills/git-flow/references/LICENSE-pstack`）
- 最後に目を通したコミット: `eb55343ae3a4756eb49fee9367d1e870992414b4`
- 追うパス:
  - `pstack/LICENSE`
  - `pstack/skills/poteto-mode/playbooks/opening-a-pr.md`
  - `pstack/skills/poteto-mode/worker.md`
- 写して同期しない。`skills/git-flow/SKILL.md` の「PR 本文の共通要件」は、pstack を参考に git-flow の言葉で書いた決まりである

参考にしている点:

- `opening-a-pr.md` の本文の長さの上限（40 行）
- `opening-a-pr.md` の Tradeoffs（レビュアーが聞いてきそうな採らなかった案だけを書く。空なら見出しを省く）
- `worker.md` の、検証のログ・実行の履歴・長い表をファイルか PR のコメントに置き、本文からリンクする決まり。git-flow は置き場所を PR のコメントに限る

採らない点:

- 本文の 6 見出し（Why / What changed / Scope / Tradeoffs / Blast Radius / Verification）。What changed・Scope・Blast Radius は git-flow の変更理由・影響範囲・確認手順と重なり、入れ替えると git-flow を使う他のリポジトリの PR の形が変わる
- PR を draft ではなく ready で開く決まり。git-flow の「途中段階なら `--draft`」と食い違う
- PR の題を `type(scope): subject` にする決まり。git-flow の commit メッセージの規約に従う
- 失敗する再現の commit を修正の commit より前に置く commit の並べ方。通常の merge で履歴を残すリポジトリでは、テストが落ちる commit が既定ブランチに入り `git bisect run` を止める
- worktree・`/deslop`・PR ツールなど、pstack の実行環境に依る手順
