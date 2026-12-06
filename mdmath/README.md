# mdmath 渲染期公式修正

Anki 里 `mdmath` 笔记类型用 KaTeX 在**前端**渲染，所以“括号自动放缩 / 重音自动加宽 / `<字母` 补空组”这三件事不必写进字段，可以在渲染时补。

这意味着 tsv 不必再靠 `wenje-codes\tools\auto_typesetting.py` 预处理才有排版：库里存的永远是原始 TeX，看得见的效果由模板那一层负责。

| 文件 | 作用 |
| --- | --- |
| `mdmath_mathfix.js` | 变换本体。`mdmathFix(tex)` 吃一段裸 tex（`$…$` 里面的内容），返回改好的 tex |
| `install.py` | 装进 Anki：拷 js 到 `collection.media`，给 `mdmath` 的 qfmt/afmt 加引用和调用 |

## 装法

```
python install.py           # 只报告要改什么
python install.py --apply   # 真装（先自动备份 collection.anki2）
```

Anki 必须关掉才能写库。装完重开 Anki，任意一张拓扑卡即可看到效果；改动是幂等的，重复跑只会打印 `already`。

## 规则（与 `~/.crossnote/parser.js` 同一套算法）

- `( ) [ ] \{ \} \langle \rangle` 按栈配对，成对补 `\left` / `\right`
- `| |` 按奇偶配对补 `\left|` / `\right|`（`\|` 与 `\\|` 不参与）
- 已有 `\left` `\right` `\big` `\Big` `\middle` 的不重复补
- `\hat`→`\widehat`、`\tilde`→`\widetilde`、`\bar`→`\overline`
- `<字母` → `<{}字母`（后接数字或反斜杠的 `<` 不动）
- `\text{…}` `\operatorname{…}` 等文字参数内部、`\sqrt[3]` 一类可选参数内部、`array/tabular` 的列格式 `{c|c}` 内部、`\\[2pt]` 的 `[2pt]` 内部，一律不动

不做两件事：不把已写的 `\big`/`\Big` 降级成 `\left`/`\right`；不把 `\(…\)` `\[…\]` 换成 `$…$`。md 侧也不做，两边保持一致。

开关在 `mdmath_mathfix.js` 顶部：`AUTO_DELIM`、`AUTO_BAR`、`ACCENT_WIDE`、`BRACE_LT`。

## 字段里不必再写这些

装上以后，`Front` / `Back` 里**不需要**再出现 `\left` `\right` `\widehat` `\widetilde` `\overline`——写了也不会坏，只是冗余。历史遗留用 `..\topology\strip_layout.py` 清：

```
python strip_layout.py           # 报告会删多少
python strip_layout.py --apply   # 改集合 + 重写 cards.tsv（先备份集合）
python strip_layout.py --tsv FILE --apply   # 只洗一个 tsv
```

它只删能安全还原的部分，遇到下列情况整段跳过并在统计里报出来：

- 该段 `\left` 与 `\right` 数量不等（不是人工配好的对）
- 含 `\left.` / `\right.`（隐形定界符）或 `\middle`
- 未转义 `|` 个数为奇数（奇偶配对会错位）
- `\|` 个数为奇数（见下）

范数双竖线顺手做改写：`\|` 按奇偶换成 `\lVert` / `\rVert`。渲染层的成对定界符表里有 `\lvert` `\rvert` `\lVert` `\rVert`，但没有 `\|`（`\|` 只走单竖线那条奇偶配对，而它被排除在外），所以 `\left\|f_n-f_m\right\|` 写成 `\lVert f_n-f_m\rVert` 才能重新长出 `\left`/`\right`。注意替换后紧跟字母时要补一个空格，否则 `\lVertf` 会被读成一个命令名——踩过这个坑。

改完拿 `..\topology\verify_strip.py` 复验：它把旧段和新段都过一遍 `mdmathFix`，再**用 Anki 自带的那份 KaTeX 各自渲染成 HTML**，剥掉只存源码的 `<annotation>` 后逐字节比。相等就说明画出来一模一样。

2026-12-06 实跑：`\left`/`\right` 各 570 → 0，`\overline` 19 → 0（改回 `\bar`），`\|` 14 → 0（改写成 7 对 `\lVert`/`\rVert`），886 个公式段 KaTeX 输出逐字节相同、0 处不符、0 处报错。

## 与另外两条路的关系

| 场景 | 谁负责 |
| --- | --- |
| `.md` 预览 | `~/.crossnote/parser.js` |
| `.qmd` / `.tex` / `.tsv` 导出 | `wenje-codes\tools\auto_typesetting.py` |
| Anki 卡片显示 | 本目录的 `mdmath_mathfix.js` |

三条路都在改同一批规则，改动任何一条都要同步另外两条，并用 `wenje-codes\tools\checks\equiv.py`（md 侧）和本目录的对拍办法（Anki 侧）验等价。

## 已知的两处不一致

1. **“命令后紧跟方括号”**：Python 侧（`const.OPT_SKIP`）把它一律当可选参数保护，于是 `\in[a,b]`、`\cup[2,3]`、`K\times[0,1]` 不会被补；md/Anki 侧只护 `\sqrt` `\smash` `\begin` `\end` 等九个命令，会补成 `\left[…\right]`。在 288 个字段上对拍，差异恰好 9 处，全是这一类，视觉上无差别。要统一的话是改 Python 的 `OPT_SKIP`。
2. **`\big` 系列**：`auto_typesetting.py` 里的 `normalize_big` 会把 `\big(` 改写成 `\left(`，md 与 Anki 都不做。所以离线处理过的 tsv 和直接看卡片可能差在 `\big` 上。

## 手机上不生效，但不会坏

`collection.media` 里下划线开头的文件会被 Anki 的媒体检查跳过，也不随 AnkiWeb 同步，所以 `_mdmath_mathfix.js` 到不了 AnkiDroid / AnkiMobile。模板里写的是 `window.mdmathFix ? window.mdmathFix(t) : t`，取不到就原样返回，退化成本次改动之前的行为，不会报错。