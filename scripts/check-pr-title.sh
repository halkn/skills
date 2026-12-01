#!/usr/bin/env bash
# PR タイトルが下の一覧の種別で始まるかを見る。
# squash merge なので PR タイトルがコミットの件名になり、scripts/next-version.sh がリリースの版を決める。
# next-version.sh は種別の無い件名も patch として通すので、ここで止める。
# GitHub の Revert ボタンが付けるタイトル(Revert "...")も通す。next-version.sh は patch として扱う。
# 使い方: PR_TITLE='feat: ...' scripts/check-pr-title.sh
set -uo pipefail

types='add|feat|fix|docs|ci|test|refactor|chore|build|perf|revert'

if [[ "${PR_TITLE-}" =~ ^(${types})(\([^\)]+\))?!?:\ [^[:space:]] ]]; then
  exit 0
fi
if [[ "${PR_TITLE-}" =~ ^Revert\ \".+\"$ ]]; then
  exit 0
fi

cat >&2 <<EOF
PR タイトルが「<種別>: <要約>」の形ではありません: ${PR_TITLE-}
種別: ${types//|/ }
破壊的変更は「<種別>!: 」。版の決め方は .claude/skills/skill-development/SKILL.md の「版の決め方」にある
EOF
exit 1
