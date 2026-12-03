# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""プラグイン halkn に skills/ 配下の skill だけが入る構成を保っているかを検証する。

プラグインは source "./" でリポジトリ直下を指すので、直下にプラグインの既定の置き場所があると
プラグインの中身が変わる。claude plugin validate はこれらを構成の誤りとしては扱わないため、ここで見る。

- 直下に skills/ 以外の既定の置き場所が無いこと。bin/ があると claude.ai と Cowork が入れない
- marketplace.json のプラグイン halkn が source "./"・strict false であること。strict が既定の true のままだと、
  plugin.json の無いプラグインを claude.ai・Cowork のマーケットプレイス同期が拒否する
  (CLI は通るので claude plugin validate では検出できない。anthropics/claude-code#91933)
- .claude-plugin/plugin.json が無いこと。strict true のまま plugin.json を置く回避策は、version が無いと
  claude plugin validate --strict の警告になり CI が落ちる
- エントリが version を持たないこと。あると、版を上げない限り利用者に commit が届かない
- エントリがコンポーネントの指定(skills など)を持たないこと。既定の skills/ の走査に足されるか、それを置き換える

使い方: uv run scripts/check-plugin-layout.py [リポジトリのルート(既定: このスクリプトの親)]
問題があれば stderr に出して終了コード 1 で終わる。
"""

import json
import sys
from pathlib import Path

PLUGIN_NAME = "halkn"

# https://code.claude.com/docs/en/plugins-reference の Standard layout と Fields の既定から skills/ と
# マニフェストを除いたもの。package.json は、lockfile と並ぶとインストール時に依存の install が走る
# (https://code.claude.com/docs/en/plugins/loading.md)。
DEFAULT_COMPONENT_PATHS = [
    "commands",
    "agents",
    "hooks",
    ".mcp.json",
    ".lsp.json",
    "output-styles",
    "workflows",
    "themes",
    "monitors",
    "bin",
    "evals",
    "package.json",
]

# マーケットプレイスのエントリで既定の走査に足す・置き換える・合わせるフィールド。
COMPONENT_FIELDS = [
    "commands",
    "agents",
    "skills",
    "hooks",
    "mcpServers",
    "lspServers",
    "outputStyles",
    "workflows",
    "themes",
    "monitors",
    "experimental",
]


def check(root: Path) -> list[str]:
    errors = [
        f"{name}: リポジトリ直下に置くとプラグイン {PLUGIN_NAME} の中身になる"
        for name in DEFAULT_COMPONENT_PATHS
        if (root / name).exists()
    ]

    if (root / ".claude-plugin" / "plugin.json").exists():
        errors.append(".claude-plugin/plugin.json: 置かない。マーケットプレイスのエントリをマニフェストにする")

    marketplace = root / ".claude-plugin" / "marketplace.json"
    try:
        data = json.loads(marketplace.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        return [*errors, f"{marketplace.relative_to(root)}: 読めない: {e}"]

    plugins = data.get("plugins") if isinstance(data, dict) else None
    if not isinstance(plugins, list) or not all(isinstance(p, dict) for p in plugins):
        return [*errors, "marketplace.json: plugins がオブジェクトの配列ではない"]

    entries = [p for p in plugins if p.get("name") == PLUGIN_NAME]
    if len(entries) != 1:
        return [*errors, f"marketplace.json: プラグイン {PLUGIN_NAME} のエントリがちょうど1つではない({len(entries)}件)"]
    entry = entries[0]

    if entry.get("source") != "./":
        errors.append(f'marketplace.json: {PLUGIN_NAME} の source が "./" ではない: {entry.get("source")!r}')
    if entry.get("strict") is not False:
        errors.append(f"marketplace.json: {PLUGIN_NAME} の strict が false ではない: {entry.get('strict')!r}")
    if "version" in entry:
        errors.append(f"marketplace.json: {PLUGIN_NAME} に version がある")
    errors.extend(
        f"marketplace.json: {PLUGIN_NAME} に {field} がある。既定の skills/ の走査に任せる"
        for field in COMPONENT_FIELDS
        if field in entry
    )
    return errors


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errors = check(root)
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
