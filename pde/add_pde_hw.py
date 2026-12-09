# -*- coding: utf-8 -*-
# 第 12 周作业题卡: 习题 2 十题 + 习题 3 七题, 只补缺 (按正面去重).
# 新卡排序: 先按章 (知识点卡取 tag 里的 pde::N, 题卡取正面"习题 N.x"的章号),
# 同章内知识点卡在前、题卡在后, 各自保持原 due 次序.
import sys, os, re, time
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection
import cards_hw12

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
MID = 1795778621728

col = Collection(COL)
did = col.decks.id(DECK)
notetype = col.models.get(MID)

def norm(s):
    return " ".join(s.replace("<br>", " ").split())

existing = set()
for nid in col.find_notes(f'deck:"{DECK}"'):
    existing.add(norm(col.get_note(nid)["Front"]))
print("existing notes:", len(existing))

added = 0
for tag, front, back in cards_hw12.CARDS:
    if norm(front) in existing:
        continue
    note = col.new_note(notetype)
    note["Front"] = front
    note["Back"] = back
    note.tags = [tag]
    col.add_note(note, did)
    added += 1
print("added:", added)

rows = col.db.all("""
select c.id, c.due, n.tags, n.flds from cards c join notes n on n.id = c.nid
where c.did = ? and c.queue = 0
""", did)

def key(r):
    tags, flds = r[2] or "", r[3] or ""
    front = flds.split("\x1f")[0]
    if "pdeq" in tags:
        m = re.search(r"习题\s*(\d+)\.", front)
        return (int(m.group(1)) if m else 99, 1, r[1], r[0])
    m = re.search(r"pde::(\d+)", tags)
    return (int(m.group(1)) if m else 99, 0, r[1], r[0])

rows = sorted(rows, key=key)
for pos, r in enumerate(rows):
    col.db.execute("update cards set due = ?, usn = -1 where id = ?", pos, r[0])
print("renumbered new cards:", len(rows))

col.db.execute("update col set mod = ?", int(time.time()))
print("notes now:", len(col.find_notes(f'deck:"{DECK}"')))
print("problem cards:", len(col.find_notes(f'deck:"{DECK}" tag:pdeq::hw12')))
sys.stdout.flush()
os._exit(0)