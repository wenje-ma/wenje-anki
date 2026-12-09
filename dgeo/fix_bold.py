# -*- coding: utf-8 -*-
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)
did = col.decks.id("微分几何")
n = 0
seen = set()
for cid in col.find_cards('deck:"微分几何"'):
    nid = col.get_card(cid).nid
    if nid in seen:
        continue
    seen.add(nid)
    note = col.get_note(nid)
    if "<b>" in note["Front"] + note["Back"]:
        note["Front"] = note["Front"].replace("<b>", "").replace("</b>", "")
        note["Back"] = note["Back"].replace("<b>", "").replace("</b>", "")
        col.update_note(note)
        n += 1
print("patched:", n, "checked:", len(seen))
sys.stdout.flush()
os._exit(0)