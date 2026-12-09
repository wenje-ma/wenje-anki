# -*- coding: utf-8 -*-
"""整副微分几何牌: 卡面公式按 md 口径去空格."""
import sqlite3, re, io, sys, time, shutil, os
from collections import Counter
sys.path.insert(0, r"D:\Documents\wenje-codes")
from md.math_space_strip.convert_span import convert_span
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"

def fix_math(s):
    out, i = [], 0
    for m in re.finditer(r"\$([^$]+)\$", s):
        out.append(s[i:m.start()])
        out.append("$" + convert_span(m.group(1), Counter()) + "$")
        i = m.end()
    out.append(s[i:])
    return "".join(out)

apply = "--apply" in sys.argv
if apply:
    shutil.copy2(COL, COL + ".bak-dgspace-20261208")
con = sqlite3.connect(COL)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
did = con.execute("select id from decks where name='微分几何'").fetchone()[0]
rows = con.execute("select id, flds from notes where id in (select nid from cards where did=?)", (did,)).fetchall()
n = 0
for nid, flds in rows:
    parts = flds.split("\x1f")
    new = [fix_math(p) for p in parts]
    if new != parts:
        n += 1
        if apply:
            con.execute("update notes set flds=?, mod=?, usn=-1 where id=?",
                        ("\x1f".join(new), int(time.time() * 1000), nid))
if apply:
    con.commit()
print("notes:", len(rows), "changed:", n, "apply:", apply)