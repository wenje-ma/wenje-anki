# -*- coding: utf-8 -*-
r"""回写 fa / topology 的 tsv: 各自保持原有列序.

fa:       标签 \t 正面 \t 背面 (无表头)
topology: 有表头 正面/背面/标签
两者都按 nid 排.
"""
import sqlite3, sys, os, shutil, tempfile

sys.stdout.reconfigure(encoding="utf-8")
COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
d = tempfile.mkdtemp()
p = os.path.join(d, "c.anki2")
shutil.copy2(COL, p)
if os.path.exists(COL + "-wal"):
    shutil.copy2(COL + "-wal", p + "-wal")
con = sqlite3.connect(p)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))


def rows(deck):
    did = con.execute("select id from decks where name=?", (deck,)).fetchone()[0]
    return con.execute("""select n.tags, n.flds from notes n join cards c on c.nid=n.id
        where c.did=? order by n.id""", (did,)).fetchall()


def w(path, deck, header, tag_first=True):
    rs = rows(deck)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        if header:
            fh.write(header + "\n")
        for tags, flds in rs:
            f, b = flds.split("\x1f")
            tags = " ".join(sorted(tags.split()))
            f, b = f.replace("\n", " "), b.replace("\n", " ")
            cols = [tags, f, b] if tag_first else [f, b, tags]
            fh.write("\t".join(cols) + "\n")
    print(deck, "回写", len(rs))


w(r"D:\Documents\wenje-anki\fa\cards.tsv", "泛函分析", None)
w(r"D:\Documents\wenje-anki\topology\cards.tsv", "拓扑", "正面\t背面\t标签", tag_first=False)
sys.stdout.flush()
