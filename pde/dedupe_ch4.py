# -*- coding: utf-8 -*-
# 修重: 同正面 (归一化后) 只留 id 最小的一张, 其余删掉; 只动 偏微分方程 牌组.
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"

col = Collection(COL)
nids = list(col.find_notes(f'deck:"{DECK}"'))
def norm(s):
    return " ".join(s.replace("<br>", " ").split())
seen = {}
drop = []
for nid in sorted(nids):
    n = col.get_note(nid)
    k = norm(n["Front"])
    if k in seen:
        drop.append((nid, n["Front"][:100].replace("\n", " ")))
    else:
        seen[k] = nid
print("total:", len(nids), "unique:", len(seen), "drop:", len(drop))
for nid, f in drop:
    print("drop", nid, f)
if drop:
    col.remove_notes([nid for nid, _ in drop])
print("now:", len(col.find_notes(f'deck:"{DECK}"')))
col.db.execute("update col set mod = ?", int(__import__("time").time()))
sys.stdout.flush()
os._exit(0)