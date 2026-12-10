# -*- coding: utf-8 -*-
import os, sys
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)
for name in ("应知应会", "拓扑"):
    did = col.decks.id(name)
    tree = col.sched.deck_due_tree(did)
    print(name, "new", tree.new_count, "learning", tree.learn_count, "review", tree.review_count)
    for ch in tree.children:
        print("  child", ch.name, ch.new_count, ch.learn_count, ch.review_count)
print("find know notes:", len(col.find_notes("tag:know")))
print("find know cards:", col.db.scalar("select count(*) from cards c join notes n on n.id=c.nid where n.tags like '%know%'"))
sys.stdout.flush()
col.close()
os._exit(0)
