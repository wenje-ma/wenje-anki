# -*- coding: utf-8 -*-
# 修 4.2 新卡里的双反斜杠: 源写成了 r"...\\pm..." 双写, 渲染成换行.
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"

col = Collection(COL)
fixed = 0
for nid in col.find_notes(f'deck:"{DECK}"'):
    n = col.get_note(nid)
    f, b = n["Front"], n["Back"]
    if "\\\\" not in f and "\\\\" not in b:
        continue
    n["Front"] = f.replace("\\\\", "\\")
    n["Back"] = b.replace("\\\\", "\\")
    col.update_note(n)
    fixed += 1
print("fixed notes:", fixed)
print("remaining:", sum(1 for nid in col.find_notes(f'deck:"{DECK}"') if "\\\\" in col.get_note(nid)["Front"]))
col.db.execute("update col set mod = ?", int(__import__("time").time()))
sys.stdout.flush()
os._exit(0)