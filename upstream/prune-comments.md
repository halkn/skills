# prune-comments の上流

`skills/prune-comments` が参考にしている skill と、確かめる対象・取り込むかを決める基準。確かめ方と取り込みの手順は `.claude/skills/skill-development/SKILL.md` の「上流の取り込み」にある。

## pstack（参考にする）

- リポジトリ: <https://github.com/cursor/plugins>（`main`。pstack は MIT。著作権表示は `skills/prune-comments/references/LICENSE-pstack`）
- 最後に目を通したコミット: `a0ddd1a6e4d568ff68fd6a7c3612192808f19c8e`
- 追うパス:
  - `pstack/LICENSE`
  - `pstack/skills/no-comments/SKILL.md`
  - `pstack/agents/comment-sicko.md`
- 写して同期しない。`skills/prune-comments/SKILL.md` と `references/reviewer.md` は、pstack を参考に prune-comments の言葉で書いた決まりである

参考にしている点:

- `comment-sicko.md` の残すコメントの一覧（ライセンス、変えられない外部に強いられた挙動、公開 API の doc コメント、コードで表せない制約へのリンク、formatter の除外）と、迷ったら消す決まり
- `comment-sicko.md` の、自分たちのコードの分かりにくさを説明するコメントは消し、名前・切り出し・型・設計の変更を求める決まり。`MUST KILL` の印を「要再設計」と呼んだ
- `comment-sicko.md` の、`IMPORTANT`・`do not remove` を根拠とせず辿って確かめる決まりと、長い弁明を短く書き直して残さない決まり
- `comment-sicko.md` の、不具合・正しさ・安全を守る規則の抑止を消す決まり
- `no-comments/SKILL.md` の、見直しを書いた本人でない subagent に任せ、結果を確かめて差し戻す手順（差し戻しは1回まで）
- `no-comments/SKILL.md` の、要再設計を範囲の中で根本から直し、症状を隠すガードを足さない決まり
- `no-comments/SKILL.md` の、制約のコメントを型・実行時の検査・テスト・lint に移すことを提案し、承認されてから移して消す決まり

採らない点:

- `comment-sicko.md` の、軽蔑を込めた口調と起動時の決まった発言。挙動に効かない
- `no-comments/SKILL.md` の `/architect`・`/why` と、poteto-mode の subagent の推論レベルの決まり。pstack の実行環境に依る。構造の変更は形をユーザーに示す手順に、辿る作業は subagent への指示に置き換えた
- `no-comments/SKILL.md` の `disable-model-invocation: true`。「コメントを整理して」の依頼で発動させる

pstack と違う点:

- `references/reviewer.md` の残すコメントに、ツールが読む指示（shebang、uv のインラインメタデータ、`//go:build` など）と、ファイル冒頭の何を扱うかの1〜2文を足した。前者は消すと動きが変わる。後者はユーザーのコメントの方針で認めている
