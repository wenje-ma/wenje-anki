# -*- coding: utf-8 -*-
# 全部卡牌换行统一为 "\n\n": <br> 与任何单换行都归一成空行分段.
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECKS = ["微分几何", "偏微分方程"]

def norm(s):
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    s = re.sub(r"[ \t]*<br\s*/?>[ \t]*", "\n\n", s, flags=re.I)
    s = re.sub(r"[ \t]+\n", "\n", s)
    s = re.sub(r"\n{2,}", "\n\n", s)
    return s.strip()

col = Collection(COL)
total = 0
for deck in DECKS:
    nids = set()
    for cid in col.find_cards('deck:"%s"' % deck):
        nids.add(col.get_card(cid).nid)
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
sys.stdout.flush()
os._exit(0)