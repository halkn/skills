# handoff の上流

`skills/handoff` が参考にしている skill と、確かめる対象・取り込むかを決める基準。確かめ方と取り込みの手順は `.claude/skills/skill-development/SKILL.md` の「上流の取り込み」にある。

## pstack（参考にする）

- リポジトリ: <https://github.com/cursor/plugins>（`main`。pstack は MIT。著作権表示は `skills/handoff/references/LICENSE-pstack`）
- 最後に目を通したコミット: `a0ddd1a6e4d568ff68fd6a7c3612192808f19c8e`
- 追うパス:
  - `pstack/LICENSE`
  - `pstack/skills/poteto-mode/playbooks/session-pickup.md`
  - `pstack/skills/poteto-mode/playbooks/pause-safely.md`
- 写して同期しない。`skills/handoff/SKILL.md` の「確かめたものと確かめていないものを分ける」と `references/issue.md` の手順 2 の「聞く前に試す」は、pstack を参考に handoff の言葉で書いた決まりである

参考にしている点:

- `session-pickup.md` の、前の記録をやり直さずに使い、引き継いだ主張は元の目的に照らして実物で確かめる決まり（前のセッションの自己申告は証拠にならない）。引き継ぎ文の書き手の側で、確認済みと未確認を項目ごとに分け、「次にやること」の先頭で受け取る側に伝える形にした
- `pause-safely.md` の、止めるときに確かめたことと、ディスクにあるもの・頭の中にしか無いものを分けて報告する決まり
- `pstack/skills/poteto-mode/SKILL.md` の Non-negotiables にある、実行すれば決まる分かれ目は聞かずに試作して決める決まり（<https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/poteto-mode/SKILL.md>）。issue・設計書を書く段階に合わせ、試す範囲を作業ディレクトリの中の、削除・外部への公開・push を伴わない操作に限った。このファイルは handoff に関係しない変更が多いので追うパスに入れない

採らない点:

- `pause-safely.md` の、止める前に未コミットの変更を `wip:` で commit する手順。commit は git-flow の手順で、引き継ぎ文を頼まれたことは commit の依頼ではない。commit していない変更が受け取る側から見えないことは、`SKILL.md` の「参照は受け取る側から開ける形にする」が扱っている
- `session-pickup.md` の、前の transcript・cloud agent の URL を探して読む手順。handoff は渡す側の skill で、受け取る側は引き継ぎ文だけを読む
- `pause-safely.md` の、再開用のメモを `/tmp/` などのファイルに書く手順。handoff は引き継ぎ文を会話の中のコードブロックで出し、ファイルに保存しない
- playbook への振り分け・subagent の使い方など、poteto-mode の実行環境に依る手順
