# -*- coding: utf-8 -*-
# 顿号 "、" 一律换成 ", " (英文逗号加空格).
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECKS = ["微分几何", "偏微分方程"]

def norm(s):
    s = s.replace("、", ", ")
    s = re.sub(r",\s*,", ",", s)
    s = re.sub(r" {2,}", " ", s)
    return s

col = Collection(COL)
total = 0
for deck in DECKS:
    nids = set(col.get_card(cid).nid for cid in col.find_cards('deck:"%s"' % deck))
    changed = 0
    for nid in nids:
        note = col.get_note(nid)
        f, b = note["Front"], note["Back"]
        nf, nb = norm(f), norm(b)
        if (nf, nb) != (f, b):
            note["Front"] = nf
            note["Back"] = nb
            col.update_note(note)
            changed += 1
    print(deck, "notes:", len(nids), "changed:", changed)
    total += changed
print("total changed:", total)

left = 0
for deck in DECKS:
    for cid in col.find_cards('deck:"%s"' % deck):
        note = col.get_note(col.get_card(cid).nid)
        left += note["Front"].count("、") + note["Back"].count("、")
print("left 顿号:", left)
sys.stdout.flush()
os._exit(0)