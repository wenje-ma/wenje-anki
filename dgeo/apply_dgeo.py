# -*- coding: utf-8 -*-
# 微分几何: 删掉 dgeo(知识点)+dgeo::计算, 保留 dgq(题卡); 按 dg1..dg10 重建知识点; 全组重置为新卡.
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
MID = 1795778621728

mods = ["dg1", "dg2", "dg3", "dg4", "dg5", "dg6", "dg7", "dg8", "dg9", "dg10"]
CARDS = []
for m in mods:
    mod = __import__(m)
    CARDS.extend(mod.CARDS)
print("cards to add:", len(CARDS))

col = Collection(COL)
did = col.decks.id(DECK)

nids = set()
for cid in col.find_cards(f'deck:"{DECK}"'):
    nids.add(col.get_card(cid).nid)
to_del = [n for n in nids if any(t.startswith("dgeo") for t in col.get_note(n).tags)]
print("delete notes:", len(to_del), "of", len(nids))
keep = [n for n in nids if n not in set(to_del)]
print("keep (题卡):", len(keep))

# 记录保留卡的旧顺序
old_due = []
for n in keep:
    for cid in col.card_ids_of_note(n):
        old_due.append((col.get_card(cid).due, cid))
old_due.sort()
print("keep cards:", len(old_due))

col.remove_notes(to_del)

notetype = col.models.get(MID)
new_cids = []
for tag, front, back in CARDS:
    note = col.new_note(notetype)
    note["Front"] = front
    note["Back"] = back
    note.tags = [tag]
    col.add_note(note, did)
    new_cids.extend(col.card_ids_of_note(note.id))
print("added cards:", len(new_cids))

# 重置整组为新卡
col.db.execute("update cards set type=0, queue=0, ivl=0, factor=0, reps=0, lapses=0, left=0, odue=0, odid=0 where did=?", did)
col.db.execute("delete from revlog where cid in (select id from cards where did=?)", did)

order = []
for cid in new_cids:
    order.append(cid)
for due, cid in old_due:
    order.append(cid)
for i, cid in enumerate(order):
    col.db.execute("update cards set due=? where id=?", i, cid)

col.save()
print("total cards in deck:", len(col.find_cards(f'deck:"{DECK}"')))
print("due range:", min(i for i in range(len(order))), max(cid for cid in order) if order else 0)
print("ordered:", len(order))
sys.stdout.flush()
os._exit(0)