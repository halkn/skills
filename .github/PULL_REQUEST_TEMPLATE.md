## 概要

<!-- 追加/変更したskillと目的を1〜2行で -->

## チェックリスト

<!-- frontmatter の name とディレクトリ名の一致・PR タイトルの種別は CI が検査する。ここには CI で確かめられない項目だけを置く -->

- [ ] `description` に具体的なトリガーフレーズが含まれている(「何をするか」ではなく「いつ使うか」)
- [ ] ローカルで動作確認済み(symlinkでの反復、`scripts/check-npx-skills.sh`、または `gh skill preview`)
- [ ] `scripts/` のスクリプトをインタプリタ経由(`bash`/`python3`)で呼んでいる
- [ ] `SKILL.md` が行数目安(約500行)以内、または詳細を `references/` に退避済み
- [ ] 秘密情報や難読化されたスクリプトが含まれていない(previewしても安全)

詳細は [.claude/skills/skill-development/SKILL.md](../.claude/skills/skill-development/SKILL.md) を参照。
