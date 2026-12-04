---
name: building-html-svg-docs
license: MIT
description: 日本語の HTML ページに SVG の図を埋め込んだ説明資料（構成図・責任分担図・ロードマップ・グラフなど）を作る・直すときに使う。何を図にするかと図の形を決め、ライト・ダークでの表示を検査し、元資料と照合してから公開するか HTML ファイルで渡す。「この設計を図入りの HTML 資料にして」「上司や事業部に見せる説明ページを作って」「ロードマップを HTML にまとめて」「この HTML 資料の図を直して」と言われたときに使う。リポジトリに置く Markdown の設計書・ADR・Runbook・README（Mermaid の図を含む）、チャットや PR の返信に添える図、スライドや PowerPoint には使わない。
---

# HTML＋SVG資料の作成と検証

読み手・色・表記の規則は、プロジェクト指示に従う。指示に色の規則がないときは、下の「既定配色」を案として示し、役割の割り当てをユーザーに確認する。

何を図にするか、どの形にするか、図に何を書くかは、手順1で `references/figure-choice.md` を読んで決める。形の候補は `references/patterns-business.md`（事業の図）と `references/patterns-dev.md`（開発の図）にある。この skill の本文は、図を HTML に埋め込み、表示を検査し、元資料と照合して公開するところを扱う。

## 手順

```text
- [ ] 1. 内容を確定する（`references/figure-choice.md` を読み、図・表・文章のどれにするかと図の形を決める。図1枚につき主張文を1つ、「〜は〜である」と言い切る文で書き出す。図ごとに元資料（どのファイル・どの決定・どのデータか）も書き出す）
- [ ] 2. HTMLを書く（下の骨組みに従う）
- [ ] 3. `scripts/check.js` で表示を確認する
- [ ] 4. 問題を直し、手順3に戻る。問題が0件になり、スクリーンショットでも崩れがなければ次へ
- [ ] 5. 図の中身を元資料と照合する（下の「元資料との照合」に従う）。図を直したら手順3に戻る。食い違いが0件になれば次へ
- [ ] 6. 公開する、または HTML ファイルとして渡す
```

確認は正確さを優先する。問題が0件になるまで繰り返してよい。

## 説明の構成

読み手が最初の1回で理解できるように、内容の並べ方を決める。出所は、Mayer のマルチメディア学習の原則（coherence・segmenting・pretraining・signaling・spatial contiguity）と、Garner & Alley の assertion-evidence 方式（主張文を図の要点にする点だけを取り入れる。見出しは名詞句にする。`figure-choice.md` の「基本の進め方」）。表と図の使い分けは HashiCorp デザインシステムの指針による。本文と図の役割分担は、この skill の整理である。

- 冒頭に結論と全体の構成（何をどの順で示すか）を置く。
- 節ごとに主張を1つにし、図は1節に1枚を基本にする。見出し・図のタイトル・主張文の書き方は `figure-choice.md` の「基本の進め方」と「どの図にも守ること」に従う。
- 図には主張の根拠になる要素だけを入れる。装飾、使わない凡例の項目、意味のない線は入れない。
- ラベルは対象の隣に直接書く。凡例との往復を読み手に強いない。
- 強調は1図につき1か所にする。色に加えて、太さやラベルでも示す。
- 本文には、図が示さないこと（理由・前提・例外）を書く。図と同じ内容を繰り返さない。
- 値を正確に読み取らせたい比較は、図より表にする。

## 骨組み

### 配色とテーマ

Claude の画面は、ルート要素に `data-theme="dark"` か `data-theme="light"` を付けることがある。付けないときだけ OS の設定（`prefers-color-scheme`）で決まる。`prefers-color-scheme` だけで切り替えると、OSとClaudeの設定が食い違ったときに図が読めなくなるため、次の構成にする。

```css
:root {
  color-scheme: light;
  --bg: #...; --fg: #...; /* ライト用の色をすべてここで定義する */
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    color-scheme: dark;
    --bg: #...; --fg: #...;
  }
}
:root[data-theme="dark"] {
  color-scheme: dark;
  --bg: #...; --fg: #...; /* 上の @media 内と同じ値にする */
}
body { background: var(--bg); color: var(--fg); }
```

- 色は必ず素の `:root` で先に定義する。ダーク側の2つのブロックは同じ値にする（check.js が食い違いを検出する）。
- `body` の背景色を明示する。透明だと Claude の画面の背景が透ける。
- 要素の色は上の変数だけで指定し、テーマのブロックの中で個別の要素に色を当てない。
- SVGの中でも同じ変数とクラスを使う。クラスの定義はページの `<style>` に置く。

### 既定配色

色の規則がないときの案。値はデジタル庁デザインシステムの色（HTML版コードスニペットの `src/global.css`、MIT、2026-12-03 に参照）から取った。ダーク側は同システムに定義が無いため、同じ色相の別の階調から選んだ。ライト・ダークとも、文字は背景と4.5:1以上、線・枠線は3:1以上になることを計算で確かめてある。

役割は、key（主たる対象・強調。1図に1か所）・ok（完了・正常）・warn（注意・未決）・err（問題・禁止）・無印（その他）の5つ。色だけで示さず、ラベルも付ける。変更の前後を描くときは、`figure-choice.md` の開発の図のルール（追加は緑、削除は赤の点線、変更は太線）に合わせ、追加に ok、削除に err を使う。上の構成に値を入れると次のとおりになる。

```css
:root {
  color-scheme: light;
  --bg: #ffffff; --fg: #1a1a1a; --muted: #4d4d4d; --line: #767676; --surface: #f2f2f2;
  --key: #0017c1; --key-bg: #e8f1fe;
  --ok: #197a4b; --ok-bg: #e6f5ec;
  --warn: #c74700; --warn-bg: #ffeee2;
  --err: #ce0000; --err-bg: #fdeeee;
  --link: #00118f; --visited: #8b008b; --focus: #000000;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    color-scheme: dark;
    --bg: #1a1a1a; --fg: #f2f2f2; --muted: #cccccc; --line: #949494; --surface: #333333;
    --key: #9db7f9; --key-bg: #000071;
    --ok: #71c598; --ok-bg: #08351f;
    --warn: #ffa66d; --warn-bg: #6d2700;
    --err: #ff9696; --err-bg: #850000;
    --link: #9db7f9; --visited: #ff8eff; --focus: #ffffff;
  }
}
:root[data-theme="dark"] {
  color-scheme: dark;
  --bg: #1a1a1a; --fg: #f2f2f2; --muted: #cccccc; --line: #949494; --surface: #333333;
  --key: #9db7f9; --key-bg: #000071;
  --ok: #71c598; --ok-bg: #08351f;
  --warn: #ffa66d; --warn-bg: #6d2700;
  --err: #ff9696; --err-bg: #850000;
  --link: #9db7f9; --visited: #ff8eff; --focus: #ffffff;
}
body { background: var(--bg); color: var(--fg); font: 16px/1.75 "Noto Sans JP", "Hiragino Sans", "Yu Gothic", Meiryo, sans-serif; letter-spacing: 0.02em; }
h1 { font-size: 32px; line-height: 1.5; letter-spacing: 0.01em; }
h2 { font-size: 24px; line-height: 1.5; }
h3 { font-size: 20px; line-height: 1.5; }
.fig-title { margin: 0 0 8px; font-weight: bold; }
a { color: var(--link); text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
a:visited { color: var(--visited); }
:focus-visible { outline: 4px solid var(--focus); outline-offset: 2px; box-shadow: 0 0 0 2px #ffd43d; border-radius: 4px; }
.t { fill: currentColor; font-size: 18px; }
.muted { fill: var(--muted); }
.node { fill: var(--surface); stroke: var(--line); stroke-width: 2; }
.node-key { fill: var(--key-bg); stroke: var(--key); stroke-width: 2; }
.node-ok { fill: var(--ok-bg); stroke: var(--ok); stroke-width: 2; }
.node-warn { fill: var(--warn-bg); stroke: var(--warn); stroke-width: 2; }
.node-err { fill: var(--err-bg); stroke: var(--err); stroke-width: 2; }
.edge { stroke: var(--line); stroke-width: 2; fill: none; }
.edge-key { stroke: var(--key); stroke-width: 2; fill: none; }
```

### 図

```html
<figure>
  <p class="fig-title">（図のタイトル。名詞句）</p>
  <div class="scroll">
    <svg viewBox="0 0 960 400" role="img" aria-label="（図が示すことを1文で）">…</svg>
  </div>
  <figcaption>（aria-label と同じ1文）</figcaption>
</figure>
```

- 図のタイトルは `figure` の先頭に置く。手順1で書き出した主張文は、figcaption と aria-label の両方に同じ文で入れる。
- SVGの中に `<style>`・`<script>`・`<foreignObject>` を入れない。
- SVGの文字は `fill: currentColor` を基本にする。ライトとダークの両方で読めるようにするためである。
- 役割は色とラベルの両方で示す。色だけに頼ると、印刷や色覚の違いで区別できなくなる。
- 図の凡例は図の中に置く。図だけを切り出して使われることがあるためである。
- 横長の図は `<div class="scroll">` で包み、SVGに `min-width: 760px` を付ける。スマートフォンでは横スクロールで見せる。
- `<g transform>` は使わず、座標で配置する。下の重なり検査が正しく動くようにするためである。

### 文字・余白・コントラスト

出所: デジタル庁デザインシステム（2026-12-03 に参照）。

- 本文は16px以上、行高は1.5以上にする（既定は16px・行高1.75・字間0.02em）。見出しは行高1.5にする。
- SVG内の文字は、表示上14px未満にしない（check.js が検査する）。viewBox幅が960でSVGの `min-width` が760なら、18px以上にすれば満たす。viewBox幅や `min-width` を変えたら、14 × viewBox幅 ÷ `min-width` で下限を計算し直す。
- 和文の書体はゴシック体にし、明朝体は使わない。`font-family` は上の既定配色のとおりにする。公開するページには、`<head>` に Google Fonts の Noto Sans JP（`https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&display=swap`）を読み込む。artifact は `fonts.googleapis.com` と `fonts.gstatic.com` からの読み込みを許可している。作業環境からは読み込めないことがあり、そのときスクリーンショットは代替フォントで描かれて字幅がずれうるので、はみ出しは余裕を持って確かめる。
- リンクの下線は消さない。
- 余白は8pxの倍数で決める。
- 文字は背景と4.5:1以上、線・枠線は背景と3:1以上のコントラストにする。ライトとダークの両方で満たす。塗りだけの図形（棒グラフの棒など）は check.js が検査しないので、目視で確かめる。

### その他

- プロジェクト指示が決定済みの項目に [決定] を付ける決まりを持つときは、[決定] 以外を含むページの冒頭に「案（推奨・未承認）・作成日」の表示を置く。決まりが無ければ、この表示も [決定] も使わない。

## 表示の確認

この skill の `scripts/check.js` を作業ディレクトリにコピーし、`node check.js page.html` で実行する。コピーしてから実行するのは、Playwright を作業ディレクトリ側から解決させ、スクリーンショットを作業ディレクトリに書かせるためである。問題が無ければ終了コード0、問題があれば1で終わる。

Playwright が見つからないと、check.js は終了コード2で止まる。そのときは手順3〜4を飛ばして先に進め、表示を確認していないことと、確認には Node.js と Playwright（`npm i -D playwright` と `npx playwright install chromium`）が要ることをユーザーに伝える。

確認する内容は次のとおり。

- 5通りの表示でスクリーンショットを撮る（PC・スマートフォン・ダーク、OSとdata-themeが食い違う2通り）
- SVG内の文字の重なり・はみ出し
- figure・figcaption・role・aria-label の有無と、aria-label と figcaption の一致
- SVG内の style・script・foreignObject
- body の背景色、ダーク時の color-scheme
- data-theme の指定が OS の設定より優先されるか（配色の一致で判定する）
- 文字のコントラスト（4.5:1以上）と、線・枠線のコントラスト（3:1以上）。ライトとダークで検査する
- SVG内の文字が、表示上14px以上か。PCと幅390の両方で検査する

check.js の結果を見たら、次を行う。

- 出力された問題を直してから、スクリーンショットを Read で開いて目視する。文字と枠の重なり、矢印の向き、凡例の抜けを確かめる。OSとdata-themeが食い違う2通りでは、図が背景に対して読めるかを確かめる。
- 和文が□で表示されたら、`fc-list :lang=ja` で和文フォントの有無を確かめる。Webフォントは作業環境から読めないことがある。その場合、スクリーンショットは代替フォントで描かれており、公開後の字幅とずれうる。

## 元資料との照合

手順4で表示の問題が0件になった後、公開する状態のページで行う。表示の修正で図の中身も変わりうるためである。

図ごとに、手順1で書き出した元資料を開き、図のスクリーンショット（`shot-1000-light-figN.png`）と HTML の SVG 内の文字・要素を突き合わせる。元資料の形式（設計メモ、チャットでの決定、表データ）が一定でないため、check.js による機械的な照合はしない。

### 観点

- 数値：図の数値・単位・日付が元資料と一致するか。
- 名称：システム・コンポーネント・チーム・工程などの名前と表記が元資料と一致するか。
- 関係と向き：矢印や線が結ぶ要素の組と矢印の向きが、元資料の関係（データの流れ、依存、責任の所在）と一致するか。元資料にある関係が図から抜けていないか。
- 凡例：凡例の各項目が図の中の色・線種と対応しているか。凡例に無い色・線種が図に無いか。
- [決定] 表示（[決定] を使うときだけ）：[決定] を付けた項目が元資料で実際に決定済みか。未決の項目に [決定] が付いていないか。冒頭の「案（推奨・未承認）」表示の要否が、決定の状態と合っているか。

### 食い違いの扱い

- 図が元資料と食い違う：図を直し、手順3に戻る。
- 元資料どうしが食い違う、または元資料に無い数値・名称が図にある：公開しない。食い違う箇所と、それぞれの元資料の記述を示してユーザーに確認する。どちらが正しいかは、この手順の中で決めない。
- 照合の結果はページに載せない。

## 公開

Artifact を公開するツール（publish_files）があるときは、それで公開する。

- 新規は publish_files で `index.html` として公開する。
- 更新は、同じ slug と最新の base_version を指定して再公開する。新しい artifact を作り直さない。
- 公開後の返答では、ページの要点を1〜2文で書く。リンクは繰り返さない。

公開するツールが無いとき（Claude Code など）は、HTML を1ファイルとしてユーザーが指定した場所か作業ディレクトリに保存し、絶対パスを伝える。`data-theme` は Claude の画面だけが付けるので、ブラウザで開いたときは OS の設定で配色が決まる。
