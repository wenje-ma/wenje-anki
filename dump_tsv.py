# -*- coding: utf-8 -*-
r"""回写 cards.tsv: 标签 \t type/queue \t 正面 \t 背面, 按 due/type/queue 排.

用法: python dump_tsv.py 牌组名 tsv路径
"""
import sqlite3, sys, os, shutil, tempfile

sys.stdout.reconfigure(encoding="utf-8")
COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK, OUT = sys.argv[1], sys.argv[2]
d = tempfile.mkdtemp()
p = os.path.join(d, "c.anki2")
shutil.copy2(COL, p)
for suf in ("-wal", "-shm"):
    if os.path.exists(COL + suf):
        shutil.copy2(COL + suf, p + suf)
con = sqlite3.connect(p)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
did = con.execute("select id from decks where name=?", (DECK,)).fetchone()[0]
rows = con.execute("""select n.tags, n.flds, c.due, c.type, c.queue from notes n
    join cards c on c.nid = n.id where c.did=? order by c.due, c.type, c.queue""", (did,)).fetchall()
with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    for tags, flds, due, t, q in rows:
        f, b = flds.split("\x1f")
        fh.write("\t".join([" ".join(sorted(tags.split())), "%d/%d" % (t, q),
                            f.replace("\n", " "), b.replace("\n", " ")]) + "\n")
print(DECK, "回写", len(rows))
sys.stdout.flush()
