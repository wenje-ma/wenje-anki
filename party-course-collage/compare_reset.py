# -*- coding: utf-8 -*-
import os, sqlite3, tempfile, shutil

APP = os.path.expandvars(r"%APPDATA%\Anki2\账户 1")
TMP = os.path.join(tempfile.gettempdir(), "anki_know_restore")
os.makedirs(TMP, exist_ok=True)

def load(name):
    src = os.path.join(APP, name)
    dst = os.path.join(TMP, name + ".anki2")
    shutil.copy2(src, dst)
    for ext in ("-wal", "-shm"):
        p = src + ext
        if os.path.exists(p):
            shutil.copy2(p, dst + ext)
    c = sqlite3.connect(dst)
    c.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    return c

def know_cards(c):
    q = """select c.id, c.queue, c.due, c.ivl, c.factor, c.reps, c.lapses, n.flds, n.tags
           from cards c join notes n on n.id=c.nid
           where n.tags like '%know%' or n.tags like '%清单%' or n.tags like '%党史%'
             or n.tags like '%关键词%' or n.tags like '%数字%'"""
    return {r[0]: r[1:] for r in c.execute(q)}

cur = load("collection.anki2")
old = load("collection.anki2.bak-dgdash-20261209")
A, B = know_cards(cur), know_cards(old)
print("current", len(A), "old", len(B))

changed = []
for cid, a in A.items():
    b = B.get(cid)
    if b is None:
        continue
    if a[:6] != b[:6]:
        changed.append((cid, b, a))
print("changed cards:", len(changed))

from collections import Counter
print("old queue changed:", Counter(x[1][0] for x in changed))
print("new queue changed:", Counter(x[2][0] for x in changed))
print("old ivl changed:", Counter(x[1][3] for x in changed).most_common(10))
print("new ivl changed:", Counter(x[2][3] for x in changed).most_common(10))
print("old reps sum:", sum(x[1][5] for x in changed), "new reps sum:", sum(x[2][5] for x in changed))
print("\nsample changed:")
for cid, b, a in changed[:15]:
    front = b[7].split("\x1f")[0][:50].replace("\n", " ")
    print(cid, "old q/ivl/due/reps/lap", b[:6], "new", a[:6], front)
cur.close(); old.close()
