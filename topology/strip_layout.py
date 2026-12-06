# -*- coding: utf-8 -*-
"""去掉字段里手工写的排版冗余: \\left \\right \\widehat \\widetilde \\overline

渲染层 (mdmath 的 _mdmath_mathfix.js) 会自动补这些, 所以源文件里不必再写。
只动公式区, 且只动“能安全还原”的公式:

  · 整段公式里 \\left 与 \\right 数量不等 -> 跳过 (不是人工配好的对)
  · 出现 \\left. / \\right. (隐形定界符) -> 跳过
  · 出现 \\middle -> 跳过
  · 未转义的 | 个数为奇数 -> 跳过 (奇偶配对会错位)

用法:
    python strip_layout.py               只看会删多少, 不动任何文件
    python strip_layout.py --apply       改集合 + 重写 cards.tsv (先备份集合)
    python strip_layout.py --tsv FILE    只处理一个 tsv, 不碰集合

改完必须验一遍: 把新字段喂给渲染层的 mdmathFix, 应当逐个还原成原样。
"""
import sys, os, re, shutil, json, datetime

SRC = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
TSV = r"D:\Documents\wenje-anki\topology\cards.tsv"
DECK = "拓扑"
SIDE = r"C:\Users\wenje\AppData\Local\Temp\topo_nids.json"

TEXT_ARG = re.compile(r"\\(?:text|mbox|textrm|textnormal|operatorname|intertext|textsf|texttt)\s*{")
OPT_ARG = re.compile(r"\\([A-Za-z]+)\*?\[")
OPT_CMD = {"sqrt", "smash", "rule", "raisebox", "makebox", "parbox", "framebox", "begin", "end"}
COL_SPEC = re.compile(r"\\begin\s*\{(?:array|array\*|tabular|tabular\*|tabularx|longtable)\}\s*\{")
BRK_OPT = re.compile(r"\\\\[ \t]*\[[^\]\n]*\]")
LR = re.compile(r"\\(?:left|right)\s*")
ACCENT = re.compile(r"\\(widehat|widetilde|overline)(?![A-Za-z])")

ACCENT_MAP = {"widehat": "hat", "widetilde": "tilde", "overline": "bar"}


def brace_end(s, i):
    d = 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            i += 2
            continue
        if c == "{":
            d += 1
        elif c == "}":
            d -= 1
            if d == 0:
                return i + 1
        i += 1
    return None


def bracket_end(s, i):
    d = 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            i += 2
            continue
        if c == "[":
            d += 1
        elif c == "]":
            d -= 1
            if d == 0:
                return i + 1
        i += 1
    return None


def delimiter_end(s, i):
    """\\left 之后那个定界符的结束位置"""
    if i >= len(s):
        return i
    if s[i] != "\\":
        return i + 1                      # ( ) [ ] | . 之类单字符
    j = i + 1
    if j < len(s) and s[j] in "{}|":
        return j + 1                      # \{ \} \|
    while j < len(s) and s[j].isalpha():
        j += 1
    return j if j > i + 1 else min(i + 2, len(s))


def protected_mask(s):
    """保护区: 文字参数、可选参数、列格式、\\[..] 的换行参数"""
    n = len(s)
    mask = bytearray(n)
    for m in TEXT_ARG.finditer(s):
        e = brace_end(s, m.end() - 1)
        if e:
            mask[m.end() - 1:e] = b"\x01" * (e - m.end() + 1)
    for m in OPT_ARG.finditer(s):
        if m.group(1) not in OPT_CMD:
            continue
        e = bracket_end(s, m.end() - 1)
        if e:
            mask[m.end() - 1:e] = b"\x01" * (e - m.end() + 1)
    for m in COL_SPEC.finditer(s):
        e = brace_end(s, m.end() - 1)
        if e:
            mask[m.end() - 1:e] = b"\x01" * (e - m.end() + 1)
    for m in BRK_OPT.finditer(s):
        mask[m.start():m.end()] = b"\x01" * (m.end() - m.start())
    return mask


NORM_BAR = re.compile(r"(?<!\\)(?:\\\\)*\\\|")


def norm_bars(s):
    """\\| 按奇偶改成 \\lVert / \\rVert。

    渲染层认 \\lvert \\rvert \\lVert \\rVert 是成对定界符 (会补 \\left \\right),
    但不认范数用的 \\|, 所以先把 \\| 换成 \\lVert \\rVert, \\left \\right 才删得掉。
    返回 (新串, 是否成功)。
    """
    mask = protected_mask(s)
    pos = [m.end() - 2 for m in NORM_BAR.finditer(s) if not mask[m.end() - 2]]
    if len(pos) % 2:
        return s, False
    out = []
    last = 0
    for k, p in enumerate(pos):
        out.append(s[last:p])
        rep = "\\lVert" if k % 2 == 0 else "\\rVert"
        nxt = s[p + 2] if p + 2 < len(s) else ""
        if nxt and nxt.isalpha():
            rep += " "          # \lVertf 会被读成一个命令名
        out.append(rep)
        last = p + 2
    out.append(s[last:])
    return "".join(out), True


def strip_span(s):
    """返回 (新串, 状态)。状态: changed / same / skip:<原因>"""
    orig = s
    left = len(re.findall(r"\\left(?![A-Za-z])", s))
    right = len(re.findall(r"\\right(?![A-Za-z])", s))
    if left != right:
        return s, "skip:left/right 数量不等"
    if re.search(r"\\(?:left|right)\s*\.", s):
        return s, "skip:含隐形定界符 ."
    if re.search(r"\\middle(?![A-Za-z])", s):
        return s, "skip:含 \\middle"
    bars = len(re.findall(r"(?<!\\)((?:\\\\)*)\|", s))
    if bars % 2:
        return s, "skip:| 个数为奇数"

    s, ok = norm_bars(s)
    if not ok:
        return s, "skip:范数 \\| 个数为奇数"

    n = len(s)
    mask = protected_mask(s)

    out = []
    i = 0
    while i < n:
        if not mask[i]:
            m = LR.match(s, i)
            if m:
                e = delimiter_end(s, m.end())
                out.append(s[m.end():e])      # 只留下定界符
                i = e
                continue
            m = ACCENT.match(s, i)
            if m:
                e = m.end()
                # 后面紧跟 { 就把整个参数一起留着, 只换命令名
                out.append("\\" + ACCENT_MAP[m.group(1)])
                i = e
                continue
        out.append(s[i])
        i += 1
    new = "".join(out)
    return new, ("changed" if new != orig else "same")


def math_spans(text):
    """与 mdmath 模板同一套取段: 先 $$..$$, 再单行 $..$"""
    spans = []
    buf = []
    pos = 0
    for m in re.finditer(r"\$\$([\s\S]+?)\$\$", text):
        spans.append((m.start(), m.end(), m.group(1)))
    covered = [(a, b) for a, b, _ in spans]
    for m in re.finditer(r"\$([^$\n]+?)\$", text):
        if any(a <= m.start() < b for a, b in covered):
            continue
        spans.append((m.start(), m.end(), m.group(1)))
    spans.sort()
    return spans


def strip_field(text):
    stats = {}
    out = []
    pos = 0
    for a, b, inner in math_spans(text):
        new, how = strip_span(inner)
        stats[how] = stats.get(how, 0) + 1
        keep = ((b - a) - len(inner)) // 2     # 两侧定界符各占这么长 ($ 或 $$)
        out.append(text[pos:a])
        out.append(text[a:a + keep] + new + text[b - keep:b])
        pos = b
    out.append(text[pos:])
    return "".join(out), stats


def esc(s):
    return s.replace("\r", "").replace("\n", "\\n")


def main():
    apply = "--apply" in sys.argv
    only_tsv = sys.argv[sys.argv.index("--tsv") + 1] if "--tsv" in sys.argv else None

    if only_tsv:
        lines = open(only_tsv, encoding="utf-8", newline="").read().split("\n")
        head, rows = lines[0], [l for l in lines[1:] if l]
        total = {}
        new_rows = []
        for line in rows:
            cells = line.split("\t")
            for k in range(min(2, len(cells))):
                cells[k], st = strip_field(cells[k])
                for kk, vv in st.items():
                    total[kk] = total.get(kk, 0) + vv
            new_rows.append("\t".join(cells))
        print("公式段统计:", total)
        if apply:
            open(only_tsv, "w", encoding="utf-8", newline="").write("\n".join([head] + new_rows) + "\n")
            print("已写", only_tsv)
        return

    sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki"]
    import anki
    anki.__path__.append(r"D:\Anki\app_packages\anki")
    from anki.collection import Collection

    if apply:
        stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        shutil.copy2(SRC, SRC + ".bak" + stamp)
        print("备份:", SRC + ".bak" + stamp)

    col = Collection(SRC)
    nids = sorted(col.find_notes('deck:"%s"' % DECK))
    total, touched = {}, 0
    data = []
    for nid in nids:
        note = col.get_note(nid)
        front, st1 = strip_field(note["Front"])
        back, st2 = strip_field(note["Back"])
        for st in (st1, st2):
            for k, v in st.items():
                total[k] = total.get(k, 0) + v
        if front != note["Front"] or back != note["Back"]:
            touched += 1
            if apply:
                note["Front"] = front
                note["Back"] = back
                col.update_note(note)
        data.append((" ".join(sorted(note.tags)), nid, front, back))
    print("公式段统计:", total)
    print(f"笔记 {len(nids)} 条, 需要改 {touched} 条")

    if apply:
        data.sort(key=lambda r: (r[0], r[1]))
        with open(TSV, "w", encoding="utf-8", newline="") as f:
            f.write("正面\t背面\t标签\n")
            for tag, nid, front, back in data:
                f.write("\t".join(esc(x) for x in (front, back, tag)) + "\n")
        json.dump([r[1] for r in data], open(SIDE, "w", encoding="utf-8"))
        print("已写", TSV)
    col.close()


if __name__ == "__main__":
    main()