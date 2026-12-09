# -*- coding: utf-8 -*-
# 用 Anki 内嵌 python 跑: 删掉 偏微分方程 全部旧卡, 按 cards_new 重建.
import sys, os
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
old = col.find_notes(f'deck:"{DECK}"')
print("old notes:", len(old))
col.remove_notes(old)
print("after remove:", len(col.find_notes(f'deck:"{DECK}"')))

notetype = col.models.get(MID)
added = 0
for tag, front, back in cards_new.CARDS:
    note = col.new_note(notetype)
    note["Front"] = front
    note["Back"] = back
    note.tags = [tag]
    col.add_note(note, did)
    added += 1

print("added:", added)
print("now notes:", len(col.find_notes(f'deck:"{DECK}"')))
sys.stdout.flush()
os._exit(0)