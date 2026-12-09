# -*- coding: utf-8 -*-
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)
single, newline, onebr, n = 0, 0, 0, 0
for deck in ["微分几何", "偏微分方程"]:
    for cid in col.find_cards('deck:"%s"' % deck):
        note = col.get_note(col.get_card(cid).nid)
        n += 1
        for s in (note["Front"], note["Back"]):
            if "\n" in s:
                newline += 1
            tags = re.findall(r"<br\s*/?>", s, re.I)
            body = s.replace("<br><br>", "")
            if re.search(r"<br\s*/?>", body, re.I):
                single += 1
print("notes:", n, "| fields with \\n:", newline, "| fields with leftover single <br>:", single)
cid = col.find_cards('deck:"偏微分方程"')[0]
print(repr(col.get_note(col.get_card(cid).nid)["Back"][:220]))
sys.stdout.flush()
os._exit(0)