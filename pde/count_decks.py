# -*- coding: utf-8 -*-
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)
rows = col.db.all("select d.name, count(*) from cards c join decks d on d.id = c.did group by d.name order by 2 desc")
tot = 0
for name, n in rows:
    print(name, n)
    tot += n
print("total cards:", tot, "notes:", col.db.scalar("select count(*) from notes"))
print("mod:", col.db.scalar("select mod from col"), "ls:", col.db.scalar("select ls from col"))
sys.stdout.flush()
os._exit(0)