#!/usr/bin/env bash
# PR タイトルが scripts/next-version.sh の読める種別で始まるかを見る。
# squash merge なので PR タイトルがコミットの件名になり、リリースの版を決める。
# 種別が無いタイトルも next-version.sh は patch として通すので、ここで止める。
# 使い方: PR_TITLE='feat: ...' scripts/check-pr-title.sh
set -uo pipefail

types='add|feat|fix|docs|ci|test|refactor|chore|build|perf|revert'

if [[ ! "${PR_TITLE-}" =~ ^(${types})(\([^\)]+\))?!?:\ [^[:space:]] ]]; then
  cat >&2 <<EOF
PR タイトルが「<種別>: <要約>」の形ではありません: ${PR_TITLE-}
種別: ${types//|/ }
破壊的変更は「<種別>!: 」。版の決め方は .claude/skills/skill-development/SKILL.md の「版の決め方」にある
EOF
  exit 1
fi
