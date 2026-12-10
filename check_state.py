# -*- coding: utf-8 -*-
r"""当前库状态: 禁项计数 + 抽样. 用法: python check_state.py [路径]"""
import sqlite3, re, sys, os, shutil, tempfile, collections
sys.stdout.reconfigure(encoding="utf-8")
SRC = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"

d = tempfile.mkdtemp()
p = os.path.join(d, "collection.anki2")
shutil.copy2(SRC, p)
for e in ("-wal", "-shm"):
    if os.path.exists(SRC + e):
        shutil.copy2(SRC + e, p + e)
con = sqlite3.connect(p)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
decks = dict(con.execute("select id, name from decks").fetchall())
did_of = {}
for nid, did in con.execute("select nid, did from cards").fetchall():
    did_of.setdefault(nid, decks.get(did, "?"))
rows = con.execute("select id, flds from notes").fetchall()
PATS = {
    "dfrac/tfrac": r"\\[dt]frac(?![a-zA-Z])",
    "big-family": r"\\(?:bigg|Bigg|big|Big)[lrm]?(?![a-zA-Z])",
    "epsilon": r"\\epsilon(?![a-zA-Z])",
    "langle/rangle": r"\\(?:langle|rangle)(?![a-zA-Z])",
    "overline": r"\\overline(?![a-zA-Z])",
    "lt/gt": r"\\(?:lt|gt)(?![a-zA-Z])",
    "qquad": r"\\qquad(?![a-zA-Z])",
    "mathbf": r"\\mathbf(?![a-zA-Z])",
    "{ }br 污染": r"<\{\}br>|\{\}br>",
    "单 <br>": r"(?<!<br>)<br>(?!<br>)",
}
print("notes:", len(rows), "decks:", {v: sum(1 for n in did_of.values() if n == v) for v in set(did_of.values())})
for name, rx in PATS.items():
    c = collections.Counter()
    for nid, f in rows:
        h = re.findall(rx, f)
        if h:
            c[did_of.get(nid, "?")] += len(h)
    print("  %-14s %4d  %s" % (name, sum(c.values()), dict(c)))
sys.stdout.flush()
