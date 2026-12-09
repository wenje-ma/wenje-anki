# -*- coding: utf-8 -*-
# 第 4 章讲义 2026-12-09 扩到 39 页, 4.2 初值问题新增 8 张卡.
# 只补缺 (按正面去重), 不动已有卡; 新卡按章序插到 ch4 末尾, 其余新卡的 due 顺延.
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection
import cards_new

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
for tag, front, back in cards_new.CARDS:
    if norm(front) in existing:
        continue
    note = col.new_note(notetype)
    note["Front"] = front
    note["Back"] = back
    note.tags = [tag]
    col.add_note(note, did)
    added += 1
print("added:", added)

# 新卡 (queue=0) 按章序重排 due: 章号取 tag 里的 pde::N, 同章保持原相对次序.
rows = col.db.all("""
select c.id, c.due, n.tags from cards c join notes n on n.id = c.nid
where c.did = ? and c.queue = 0
""", did)
def chap(tags):
    m = re.search(r"pde::(\d+)", tags or "")
    return int(m.group(1)) if m else 99
rows = sorted(rows, key=lambda r: (chap(r[2]), r[1], r[0]))
for pos, (cid, _due, _tags) in enumerate(rows):
    col.db.execute("update cards set due = ?, usn = -1 where id = ?", pos, cid)
print("renumbered new cards:", len(rows))

col.db.execute("update col set mod = ?", int(__import__("time").time()))
print("notes now:", len(col.find_notes(f'deck:"{DECK}"')))
sys.stdout.flush()
os._exit(0)