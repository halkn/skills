---
name: building-html-svg-docs
license: MIT
description: 日本語のHTMLページにSVG図を埋め込んだ説明資料を、何を図にするか・どの形にするかの判断から、表示の確認、元資料との照合、公開まで通して作る。構成図・責任分担図・ロードマップ・グラフなどのHTML資料を作る・直すときに使う。
---

# HTML＋SVG資料の作成と検証

読み手・色・表記の規則は、プロジェクト指示に従う。指示に色の規則がないときは、下の「既定配色」を案として示し、役割の割り当てをユーザーに確認する。

何を図にするか、どの形にするか、図に何を書くかは、手順1で `references/figure-choice.md` を読んで決める。形の候補は `references/patterns-business.md`（事業の図）と `references/patterns-dev.md`（開発の図）にある。この skill の本文は、図を HTML に埋め込み、表示を検査し、元資料と照合して公開するところを扱う。

## 手順

```text
- [ ] 1. 内容を確定する（`references/figure-choice.md` を読み、図・表・文章のどれにするかと図の形を決める。伝えたいことを図1枚につき1つの主張文で書き出す。主張文は「〜は〜である」と言い切る文にし、図の直後の要点の行（figcaption）に使う。見出しと図のタイトルには入れず、論点を示す名詞句にする。図ごとに元資料（どのファイル・どの決定・どのデータか）も書き出す）
- [ ] 2. HTMLを書く（下の骨組みに従う）
- [ ] 3. check.js で表示を確認する
- [ ] 4. 問題を直し、手順3に戻る。問題が0件になり、スクリーンショットでも崩れがなければ次へ
- [ ] 5. 図の中身を元資料と照合する（下の「元資料との照合」に従う）。図を直したら手順3に戻る。食い違いが0件になれば次へ
- [ ] 6. 公開する
```

確認は正確さを優先する。問題が0件になるまで繰り返してよい。

## 説明の構成

読み手が最初の1回で理解できるように、内容の並べ方を決める。出所は、Mayer のマルチメディア学習の原則（coherence・segmenting・pretraining・signaling・spatial contiguity）と、Garner & Alley の assertion-evidence 方式（主張文を図の要点にする点だけを取り入れる。見出しは名詞句にする。`figure-choice.md` の「基本の進め方」）。表と図の使い分けは HashiCorp デザインシステムの指針による。本文と図の役割分担は、この skill の整理である。

- 冒頭に結論と全体の構成（何をどの順で示すか）を置く。
- 節ごとに主張を1つにし、図は1節に1枚を基本にする。節の見出しは論点を示す名詞句にし、主張文は見出しの直後の要点の行に書く。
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

- 図のタイトルは `figure` の先頭に名詞句で置く。手順1で書き出した主張文は、figcaption と aria-label の両方に同じ文で入れる。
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

- [決定] 以外を含むページでは、冒頭に「案（推奨・未承認）・作成日」の表示を置く。

## 表示の確認

次の内容を作業ディレクトリに `check.js` として保存し、`node check.js page.html` で実行する。Playwright は導入済みの環境を前提とする。

確認する内容は次のとおり。

- 5通りの表示でスクリーンショットを撮る（PC・スマートフォン・ダーク、OSとdata-themeが食い違う2通り）
- SVG内の文字の重なり・はみ出し
- figure・figcaption・role・aria-label の有無と、aria-label と figcaption の一致
- SVG内の style・script・foreignObject
- body の背景色、ダーク時の color-scheme
- data-theme の指定が OS の設定より優先されるか（配色の一致で判定する）
- 文字のコントラスト（4.5:1以上）と、線・枠線のコントラスト（3:1以上）。ライトとダークで検査する
- SVG内の文字が、表示上14px以上か。PCと幅390の両方で検査する

```js
const { chromium } = require('playwright');
const path = require('path');

// 幅1000はPC、390はスマートフォンを想定。
// theme は Claude の画面がルート要素に付ける data-theme（null は付けない場合）。
const cases = [
  { name: '1000-light', w: 1000, scheme: 'light', theme: null },
  { name: '390-light', w: 390, scheme: 'light', theme: null },
  { name: '1000-dark', w: 1000, scheme: 'dark', theme: null },
  { name: '1000-osdark-themelight', w: 1000, scheme: 'dark', theme: 'light' },
  { name: '1000-oslight-themedark', w: 1000, scheme: 'light', theme: 'dark' },
];

// 配色の比較に使う値。body と SVG 内の図形・文字の計算済みの色を集める。
function colorSignature() {
  const cs = (el) => getComputedStyle(el);
  const out = [cs(document.body).color, cs(document.body).backgroundColor, cs(document.documentElement).colorScheme];
  document.querySelectorAll('svg text, svg rect, svg path, svg line, svg polygon').forEach((el) => {
    const s = cs(el);
    out.push(`${s.fill}|${s.stroke}`);
  });
  return out.join(';');
}

function structureIssues() {
  const out = [];
  const bg = getComputedStyle(document.body).backgroundColor;
  if (bg === 'rgba(0, 0, 0, 0)' || bg === 'transparent') out.push('body の背景色が透明');
  document.querySelectorAll('svg').forEach((svg, si) => {
    const n = `図${si + 1}`;
    const fig = svg.closest('figure');
    const cap = fig && fig.querySelector('figcaption');
    const capText = cap ? cap.textContent.trim() : '';
    const label = (svg.getAttribute('aria-label') || '').trim();
    if (!fig) out.push(`${n}: figure で包まれていない`);
    else if (!capText) out.push(`${n}: figcaption がない、または空`);
    if (svg.getAttribute('role') !== 'img') out.push(`${n}: role="img" がない`);
    if (!label) out.push(`${n}: aria-label がない、または空`);
    else if (capText && label !== capText) out.push(`${n}: aria-label と figcaption の文が一致しない`);
    if (svg.querySelector('style, script, foreignObject')) out.push(`${n}: SVG の中に style・script・foreignObject がある`);
  });
  return out;
}

function layoutIssues() {
  const out = [];
  document.querySelectorAll('svg').forEach((svg, si) => {
    const vb = svg.viewBox.baseVal;
    const ts = [...svg.querySelectorAll('text')].map((t) => ({ t: t.textContent.trim(), b: t.getBBox() }));
    ts.forEach(({ t, b }) => {
      if (vb && vb.width && (b.x < vb.x || b.y < vb.y || b.x + b.width > vb.x + vb.width || b.y + b.height > vb.y + vb.height)) out.push(`図${si + 1}: はみ出し「${t}」`);
    });
    for (let i = 0; i < ts.length; i++) for (let j = i + 1; j < ts.length; j++) {
      const a = ts[i].b, c = ts[j].b;
      if (a.x < c.x + c.width && c.x < a.x + a.width && a.y < c.y + c.height && c.y < a.y + a.height) out.push(`図${si + 1}: 重なり「${ts[i].t}」「${ts[j].t}」`);
    }
  });
  return out;
}

// 表示上の文字サイズ。viewBox が縮小されて表示されるときの倍率を掛ける。
function textSizeIssues() {
  const out = [];
  document.querySelectorAll('svg').forEach((svg, si) => {
    const vb = svg.viewBox.baseVal;
    const scale = vb && vb.width ? svg.getBoundingClientRect().width / vb.width : 1;
    svg.querySelectorAll('text').forEach((t) => {
      const px = parseFloat(getComputedStyle(t).fontSize) * scale;
      if (px < 14) out.push(`図${si + 1}: 文字が小さい（表示上 ${px.toFixed(1)}px、14px 未満）「${t.textContent.trim()}」`);
    });
  });
  return out;
}

// 文字は背景と 4.5:1 以上、線・枠線は背景と 3:1 以上。
// 背景は、その要素を内側に含み DOM で先に現れる図形の塗りを重ねて求め、無ければ body の背景色とする。
// 塗りだけの図形（棒グラフの棒など）は検査しない。
function contrastIssues() {
  const out = [];
  const parse = (s) => {
    const m = /^rgba?\((.+)\)$/.exec((s || '').trim());
    if (!m) return null;
    const v = m[1].split(/[\s,/]+/).filter(Boolean).map(Number);
    return v.length >= 3 && v.every((x) => !Number.isNaN(x)) ? { r: v[0], g: v[1], b: v[2], a: v.length > 3 ? v[3] : 1 } : null;
  };
  const over = (f, b) => ({ r: f.r * f.a + b.r * (1 - f.a), g: f.g * f.a + b.g * (1 - f.a), b: f.b * f.a + b.b * (1 - f.a), a: 1 });
  const lum = (c) => {
    const t = [c.r, c.g, c.b].map((x) => { const v = x / 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; });
    return 0.2126 * t[0] + 0.7152 * t[1] + 0.0722 * t[2];
  };
  const ratio = (a, b) => { const [hi, lo] = [lum(a), lum(b)].sort((x, y) => y - x); return (hi + 0.05) / (lo + 0.05); };
  const page = parse(getComputedStyle(document.body).backgroundColor);
  const pageBg = page && page.a === 1 ? page : { r: 255, g: 255, b: 255, a: 1 };
  document.querySelectorAll('svg').forEach((svg, si) => {
    const n = `図${si + 1}`;
    const vb = svg.viewBox.baseVal;
    const shapes = [...svg.querySelectorAll('rect, circle, ellipse, polygon, path')];
    const inside = (a, b) => a.x <= b.x + 0.5 && a.y <= b.y + 0.5 && a.x + a.width >= b.x + b.width - 0.5 && a.y + a.height >= b.y + b.height - 0.5;
    const bgOf = (el) => {
      const box = el.getBBox();
      let bg = pageBg;
      for (const s of shapes) {
        if (s === el || !(s.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_FOLLOWING)) continue;
        const f = parse(getComputedStyle(s).fill);
        if (f && f.a > 0 && inside(s.getBBox(), box)) bg = over(f, bg);
      }
      return bg;
    };
    svg.querySelectorAll('text').forEach((t) => {
      const fg = parse(getComputedStyle(t).fill);
      if (!fg) { out.push(`${n}: 文字の色を解析できない「${t.textContent.trim()}」`); return; }
      const bg = bgOf(t);
      const r = ratio(over(fg, bg), bg);
      if (r < 4.5) out.push(`${n}: 文字のコントラスト ${r.toFixed(2)}:1（4.5:1 未満）「${t.textContent.trim()}」`);
    });
    svg.querySelectorAll('line, polyline, path, rect, circle, ellipse, polygon').forEach((el) => {
      const cs = getComputedStyle(el);
      const stroke = parseFloat(cs.strokeWidth) > 0 ? parse(cs.stroke) : null;
      if (!stroke || stroke.a === 0) return;
      const b = el.getBBox();
      if (vb && b.width >= vb.width - 1 && b.height >= vb.height - 1) return;
      const bg = bgOf(el);
      const r = ratio(over(stroke, bg), bg);
      if (r < 3) out.push(`${n}: 線・枠線のコントラスト ${r.toFixed(2)}:1（3:1 未満）<${el.tagName}>`);
    });
  });
  return out;
}

(async () => {
  const file = process.argv[2];
  const b = await chromium.launch();
  const sig = {};
  const issues = [];
  for (const c of cases) {
    const p = await b.newPage({ viewport: { width: c.w, height: 900 }, colorScheme: c.scheme });
    await p.goto('file://' + path.resolve(file));
    if (c.theme) await p.evaluate((t) => document.documentElement.setAttribute('data-theme', t), c.theme);
    await p.waitForTimeout(800);
    await p.screenshot({ path: `shot-${c.name}-page.png`, fullPage: true });
    const figs = await p.$$('figure');
    for (let i = 0; i < figs.length; i++) await figs[i].screenshot({ path: `shot-${c.name}-fig${i + 1}.png` });
    sig[c.name] = await p.evaluate(colorSignature);
    if (c.name === '1000-light' || c.name === '1000-dark') {
      issues.push(...(await p.evaluate(contrastIssues)).map((m) => `[${c.name}] ${m}`));
    }
    if (c.name === '1000-light' || c.name === '390-light') {
      issues.push(...(await p.evaluate(textSizeIssues)).map((m) => `[${c.name}] ${m}`));
    }
    if (c.name === '1000-light') {
      issues.push(...(await p.evaluate(layoutIssues)), ...(await p.evaluate(structureIssues)));
    }
    if (c.name === '1000-dark') {
      const scheme = await p.evaluate(() => getComputedStyle(document.documentElement).colorScheme);
      if (!scheme.includes('dark')) issues.push('ダーク表示で color-scheme が dark になっていない');
    }
    await p.close();
  }
  await b.close();
  // data-theme の指定が OS の設定より優先されているかを、配色の一致で確かめる
  if (sig['1000-dark'] === sig['1000-light']) issues.push('ダーク用の配色が定義されていない（ライトと同じ色）');
  if (sig['1000-osdark-themelight'] !== sig['1000-light']) issues.push('data-theme="light" のとき、OS がダークだとライトの配色にならない');
  if (sig['1000-oslight-themedark'] !== sig['1000-dark']) issues.push('data-theme="dark" のとき、OS がライトだとダークの配色にならない');
  console.log(issues.length ? issues.join('\n') : '問題: 0件');
})();
```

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
- [決定] 表示：[決定] を付けた項目が元資料で実際に決定済みか。未決の項目に [決定] が付いていないか。冒頭の「案（推奨・未承認）」表示の要否が、決定の状態と合っているか。

### 食い違いの扱い

- 図が元資料と食い違う：図を直し、手順3に戻る。
- 元資料どうしが食い違う、または元資料に無い数値・名称が図にある：公開しない。食い違う箇所と、それぞれの元資料の記述を示してユーザーに確認する。どちらが正しいかは、この手順の中で決めない。
- 照合の結果はページに載せない。

## 公開

- 新規は publish_files で `index.html` として公開する。
- 更新は、同じ slug と最新の base_version を指定して再公開する。新しい artifact を作り直さない。
- 公開後の返答では、ページの要点を1〜2文で書く。リンクは繰り返さない。
