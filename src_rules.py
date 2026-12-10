# -*- coding: utf-8 -*-
r"""卡面源 .py 的 md 禁项: 统计并改(源里是 r\"\"\" 单反斜杠形式).

用法: python src_rules.py [--apply]
"""
import re, sys, glob, os, py_compile

sys.stdout.reconfigure(encoding="utf-8")
PATTERNS = [
    (r"\\[dt]frac(?![a-zA-Z])", r"\\frac"),
    (r"\\(?:bigg|Bigg|big|Big)[lrm]?(?=[()\[\]{}|/\\])", ""),
    (r"\\epsilon(?![a-zA-Z])", r"\\varepsilon"),
    (r"\\langle(?![a-zA-Z])", r"\\lang"),
    (r"\\rangle(?![a-zA-Z])", r"\\rang"),
    (r"\\overline(?![a-zA-Z])", r"\\bar"),
    (r"\\qquad(?![a-zA-Z])", r"\\quad"),
    (r"\\vert(?![a-zA-Z])", r"\\rvert"),
    (r"\\Vert(?![a-zA-Z])", r"\\rVert"),
    (r"\\mathbf[ \t]*\{?R\}", r"\\mathbb{R}"),
    (r"\\mathbf[ \t]*\{?1\}", r"\\mathbb{1}"),
    (r"\\left[ \t]*(?=[(\[\]])", ""),
    (r"\\left[ \t]*\\\{", r"\\{"),
    (r"\\right[ \t]*(?=[)\]])", ""),
    (r"\\right[ \t]*\\\}", r"\\}"),
]
SKIP = {"build_offline.py", "check_state.py", "final_check.py", "dump_tsv.py",
        "dump_tsv_fa.py", "src_rules.py"}
files = sorted(glob.glob(r"D:\Documents\wenje-anki\*\*.py"))
apply = "--apply" in sys.argv
total, touched = 0, []
for fp in files:
    if os.path.basename(fp) in SKIP:
        continue
    s = open(fp, encoding="utf-8").read()
    orig = s
    hits = 0
    for rx, rep in PATTERNS:
        hits += len(re.findall(rx, s))
        s = re.sub(rx, rep, s)
    if hits:
        total += hits
        print("%-50s %3d" % (os.path.relpath(fp, r"D:\Documents\wenje-anki"), hits))
        if apply and s != orig:
            open(fp, "w", encoding="utf-8", newline="\n").write(s)
            touched.append(fp)
print("合计", total, "改了", len(touched), "个文件")
for fp in touched:
    try:
        py_compile.compile(fp, doraise=True)
    except Exception as e:
        print("!! 编译失败", fp, e)
print("编译检查完毕")
sys.stdout.flush()
