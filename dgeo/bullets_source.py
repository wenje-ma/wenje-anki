# -*- coding: utf-8 -*-
"""把 dgeo 源码副本 (dg1..dg10.py 与 rewrite_*.py) 里的小问编号同步成 "- ",
口径与库一致, 只改文本不动逻辑. 卡面真相仍在 Anki 库, 这里只是让重跑脚本不回退.
用法: python bullets_source.py [--apply]
"""
import re, io, sys, os, glob

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bullets import FIX, HEAD

FILES = sorted(glob.glob(os.path.join(HERE, "dg[0-9]*.py"))) + \
    sorted(glob.glob(os.path.join(HERE, "rewrite_*.py"))) + \
    sorted(glob.glob(os.path.join(HERE, "revise_ch1_*.py")))
FILES = [f for f in FILES if os.path.basename(f) not in ("bullets.py", "bullets_source.py")]

NEW = {}
for (nid, side), pairs in FIX.items():
    for old, new in pairs:
        NEW[old] = new

apply = "--apply" in sys.argv
for path in FILES:
    src = open(path, encoding="utf-8").read()
    out = src
    for old, new in NEW.items():
        out = out.replace(old, new)
    n_before = len(HEAD.findall(out))
    out = HEAD.sub(lambda m: m.group("sep") + m.group("sp") + "- ", out)
    while "<br><br> " in out or " <br><br>" in out:
        out = out.replace("<br><br> ", "<br><br>").replace(" <br><br>", "<br><br>")
    n_after = len(HEAD.findall(out))
    print(os.path.basename(path), "标记:", n_before, "->", n_after, "变化:" if out != src else "无改动",
          out != src)
    if apply and out != src:
        open(path, "w", encoding="utf-8", newline="\n").write(out)
print("apply:", apply)