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

- `references/reviewer.md` の残すコメントに、ツールや実行時の処理が読むもの（shebang、uv のインラインメタデータ、`--help` に使われる docstring など）を足し、当たるか迷ったら消さずに残すことにした。消すと動きが変わり、テストで気づけないことがある
- 制約のコメントと、正しさを守る規則の抑止は、subagent が消さずに報告する。制約のコメントは検査に移すかが決まってから、抑止は抑えていた問題を直してから消す。pstack は subagent が先に消すが、承認されなかったときに制約が報告にしか残らず、抑止は直すまで lint・型検査が落ちる
- 作業ツリーに未コミットの変更か未追跡のファイルがあれば、始める前に commit か stash をユーザーに頼んで止まる。差し戻しで subagent の変更だけを取り消し、ユーザーの変更を巻き込まないため
- 既定の範囲は、ファイル全体でなく、既定のブランチから分かれた後に足した・変えた行にする。pstack は diff を範囲にするが、ファイル単位か行単位かを書いていない。行単位にするのは、1 行の変更でほかの人のコメントまで消さないため
