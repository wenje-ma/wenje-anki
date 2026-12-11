# -*- coding: utf-8 -*-
# 热方程习题集 56 张题卡入库: 正面照抄题干, 背面只写思路, 建完一律暂停 (queue=-1).
# 排序: 按章交错 -- pde::N 知识点卡 -> 该章 hw12 题卡 -> 该章习题集题卡; 习题集归第 3 章 (热方程).
import sys, os, re, time, importlib
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
MID = 1795778621728
HEAT_CH = 3   # 热方程那章


def norm(s):
    return " ".join(s.replace("<br>", " ").split())


cards = []
for i in range(1, 10):
    mod = importlib.import_module("cards_heat_%d" % i)
    cards.extend(mod.CARDS)
print("source cards:", len(cards))

col = Collection(COL)
did = col.decks.id(DECK)
notetype = col.models.get(MID)

existing = {}
for nid in col.find_notes('deck:"%s"' % DECK):
    existing[norm(col.get_note(nid)["Front"])] = nid
print("existing notes:", len(existing))

added_nids, dup = [], 0
for tag, front, back in cards:
    if norm(front) in existing:
        dup += 1
        print("skip dup:", front[:40])
        continue
    note = col.new_note(notetype)
    note["Front"] = front
    note["Back"] = back
    note.tags = [tag]
    col.add_note(note, did)
    added_nids.append(note.id)

new_cids = []
for nid in added_nids:
    new_cids.extend(col.get_note(nid).card_ids())
print("added:", len(added_nids), "dup:", dup, "new cards:", len(new_cids))

if new_cids:
    col.sched.suspend_cards(new_cids)
print("suspended new cards:", len(new_cids))

# 全牌组重排
rows = col.db.all("""
select c.id, c.due, n.tags, n.flds from cards c join notes n on n.id = c.nid
where c.did = ?
""", did)
print("cards total:", len(rows))

plan = []
for cid, due, tags, flds in rows:
    tags, flds = tags or "", flds or ""
    front = flds.split("\x1f")[0]
    m = re.search(r"pde::(\d+)", tags)
    if "pdeq::heat" in tags:
        m2 = re.search(r"习题\s*(\d+)", front)
        plan.append((HEAT_CH, 2, int(m2.group(1)) if m2 else 99, due, cid))
    elif "pdeq" in tags:
        m2 = re.search(r"习题\s*(\d+)\.", front)
        plan.append((int(m2.group(1)) if m2 else 99, 1, 0, due, cid))
    else:
        plan.append((int(m.group(1)) if m else 99, 0, 0, due, cid))

plan.sort()
for pos, (_ch, _k, _s, _d, cid) in enumerate(plan):
    col.db.execute("update cards set due = ?, usn = -1 where id = ?", pos, cid)
print("renumbered:", len(plan))
col.db.execute("update col set mod = ?", int(time.time()))

stats = col.db.all("""
select case when c.queue = -1 then 'susp' else 'live' end, count(*)
from cards c where c.did = ? group by 1
""", did)
print("deck:", stats)
print("heat:", len(col.find_notes('deck:"%s" tag:pdeq::heat' % DECK)))
print("total notes:", len(col.find_notes('deck:"%s"' % DECK)))

head = col.db.all("""
select n.tags, n.flds, c.due, c.queue from cards c join notes n on n.id = c.nid
where c.did = ? order by c.due
""", did)
for t, f, d, q in head:
    print("%5d q=%2d %-12s %s" % (d, q, t, f.split("\x1f")[0][:46]))
sys.stdout.flush()
os._exit(0)