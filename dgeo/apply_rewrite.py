# -*- coding: utf-8 -*-
"""按 nid 覆盖卡面: 用法 python apply_rewrite.py rewrite_ch02_04.py [...] [--apply]"""
import sqlite3, re, io, sys, time, shutil, importlib.util, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"

def plain(s):
    t = re.sub(r"<br\s*/?>", " ", s)
    t = re.sub(r"\$[^$]*\$", " ", t)
    t = re.sub(r"\*\*", "", t)
    return re.sub(r"\s+", " ", t).strip()[:100]

paths = [a for a in sys.argv[1:] if a.endswith(".py")]
apply = "--apply" in sys.argv
pairs = []
for p in paths:
    spec = importlib.util.spec_from_file_location("mod_%d" % len(pairs), p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    pairs += m.CARDS
    print(os.path.basename(p), "cards:", len(m.CARDS))
print("total:", len(pairs))
if len({n for n, _, _ in pairs}) != len(pairs):
    print("!! duplicate nid")
con = sqlite3.connect(COL)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
n = 0
for nid, f, b in pairs:
    row = con.execute("select flds from notes where id=?", (nid,)).fetchone()
    if row is None:
        print("!! missing nid", nid)
        continue
    new = f + "\x1f" + b
    if row[0] == new:
        continue
    n += 1
    if apply:
        con.execute("update notes set flds=?, mod=?, usn=-1, sfld=? where id=?",
                    (new, int(time.time() * 1000), plain(f), nid))
if apply:
    con.commit()
print("changed:", n, "apply:", apply)