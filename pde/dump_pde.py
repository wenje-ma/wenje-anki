import sqlite3, os, shutil, tempfile
src = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1"
t = tempfile.mkdtemp()
for suf in ["", "-wal"]:
    p = os.path.join(src, "collection.anki2" + suf)
    if os.path.exists(p):
        shutil.copy(p, os.path.join(t, "c.anki2" + suf))
con = sqlite3.connect(os.path.join(t, "c.anki2"))
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
cur = con.cursor()
rows = cur.execute("""
select n.tags, n.flds from notes n join cards c on c.nid=n.id join decks d on d.id=c.did
where d.name='偏微分方程' order by c.due, n.id
""").fetchall()
lines = []
for tags, flds in rows:
    p = flds.split("\x1f")
    lines.append("\t".join([tags.strip(), p[0], p[1] if len(p) > 1 else ""]))
out = r"D:\Documents\wenje-anki\pde\cards.tsv"
open(out, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
print("wrote", len(lines))