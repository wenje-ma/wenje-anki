# -*- coding: utf-8 -*-
# 全牌组重排: 知识点卡按章在前 (pde::N), 题卡按章接在后面 (pdeq, 正面"习题 N.x"的章号),
# 章内保持原有 due 次序; 第 4 章新补的 7 张按讲义页序插在老卡之后.
# 上一版只重排 queue=0, 新增知识点卡与暂停中的题卡 due 撞号, 故这里对全部卡重排.
import sys, os, re, time
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection
import cards_ch4c

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"

# 讲义页序: 正则性 p.40, 推迟势 p.41, 二维 p.42, 区域 p.44, Huygens p.46, 能量 p.49, E_0 p.50
READ_ORDER = [6, 0, 1, 2, 3, 4, 5]   # cards_ch4c.CARDS 的下标

col = Collection(COL)
did = col.decks.id(DECK)


def norm(s):
    return " ".join(s.replace("<br>", " ").split())


seq = {}
for rank, idx in enumerate(READ_ORDER):
    seq[norm(cards_ch4c.CARDS[idx][1])] = rank

rows = col.db.all("""
select c.id, c.due, n.tags, n.flds from cards c join notes n on n.id = c.nid
where c.did = ?
""", did)
print("cards:", len(rows))

plan = []
for cid, due, tags, flds in rows:
    tags, flds = tags or "", flds or ""
    front = flds.split("\x1f")[0]
    d = due
    if norm(front) in seq:
        d = 1000 + seq[norm(front)]
    if "pdeq" in tags:
        m = re.search(r"习题\s*(\d+)\.", front)
        ch, kind = (int(m.group(1)) if m else 99), 1
    else:
        m = re.search(r"pde::(\d+)", tags)
        ch, kind = (int(m.group(1)) if m else 99), 0
    plan.append((ch, kind, d, cid))

plan.sort()
for pos, (ch, kind, d, cid) in enumerate(plan):
    col.db.execute("update cards set due = ?, usn = -1 where id = ?", pos, cid)
print("renumbered:", len(plan))
col.db.execute("update col set mod = ?", int(time.time()))

order = col.db.all("""
select n.tags, n.flds from cards c join notes n on n.id = c.nid
where c.did = ? order by c.due limit 8
""", did)
for t, f in order[-4:]:
    print(t, "|", f.split("\x1f")[0][:60])
sys.stdout.flush()
os._exit(0)