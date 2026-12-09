# -*- coding: utf-8 -*-
# 把 cards_hw12.CARDS 的背面回灌到已入库的题卡 (按正面归一化匹配), 再按
# 章 → (知识点卡, 题卡) → 题号 重排新卡 due.
import sys, os, re, time
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
import cards_hw12

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"

col = Collection(COL)
did = col.decks.id(DECK)

def norm(s):
    return " ".join(s.replace("<br>", " ").split())

notes = {}
for nid in col.find_notes(f'deck:"{DECK}"'):
    n = col.get_note(nid)
    notes[norm(n["Front"])] = nid

now = int(time.time())
updated = 0
for tag, front, back in cards_hw12.CARDS:
    nid = notes.get(norm(front))
    if nid is None:
        print("MISSING", front[:40])
        continue
    row = col.db.first("select flds from notes where id = ?", nid)
    f_old, b_old = (row[0].split("\x1f") + [""])[:2]
    if b_old != back:
        flds = f_old + "\x1f" + back
        col.db.execute("update notes set flds = ?, mod = ?, usn = -1 where id = ?", flds, now, nid)
        updated += 1
print("backs updated:", updated)

rows = col.db.all("""
select c.id, c.due, n.tags, n.flds from cards c join notes n on n.id = c.nid
where c.did = ? and c.queue = 0
""", did)

def key(r):
    tags, flds = r[2] or "", r[3] or ""
    front = flds.split("\x1f")[0]
    if "pdeq" in tags:
        m = re.search(r"习题\s*(\d+)\.(\d+)", front)
        return (int(m.group(1)) if m else 99, 1, int(m.group(2)) if m else 99, r[1], r[0])
    m = re.search(r"pde::(\d+)", tags)
    return (int(m.group(1)) if m else 99, 0, 0, r[1], r[0])

rows = sorted(rows, key=key)
for pos, r in enumerate(rows):
    col.db.execute("update cards set due = ?, usn = -1 where id = ?", pos, r[0])
print("renumbered:", len(rows))
col.db.execute("update col set mod = ?", now)
print("notes now:", len(col.find_notes(f'deck:"{DECK}"')))
sys.stdout.flush()
os._exit(0)