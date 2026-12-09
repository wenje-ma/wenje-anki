# -*- coding: utf-8 -*-
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
col = Collection(COL)
did = col.decks.id(DECK)
cids = col.find_cards(f'deck:"{DECK}"')
rows = []
bad = []
lens = []
for cid in cids:
    c = col.get_card(cid)
    n = col.get_note(c.nid)
    f, b = n["Front"], n["Back"]
    rows.append((c.due, c.type, c.queue, " ".join(n.tags), f, b))
    lens.append(len(b))
    txt = re.sub(r"<br\s*/?>", "", f + b)
    for ch in "<>":
        if ch in txt:
            bad.append((n.id, ch, txt[max(0, txt.find(ch) - 20):txt.find(ch) + 20]))
rows.sort()
with open(r"D:\Documents\wenje-anki\dgeo\cards.tsv", "w", encoding="utf-8", newline="\n") as fh:
    for due, t, q, tags, f, b in rows:
        fh.write("\t".join([tags, str(t) + "/" + str(q), f.replace("\n", " "), b.replace("\n", " ")]) + "\n")

print("cards:", len(cids))
print("new(0/0):", sum(1 for r in rows if r[1] == 0 and r[2] == 0))
print("back len min/avg/max:", min(lens), sum(lens) // len(lens), max(lens))
print("bad angle brackets:", len(bad))
for x in bad[:10]:
    print(x)
print("revlog rows for deck:", col.db.scalar("select count(*) from revlog where cid in (select id from cards where did=?)", did))
print("tags sample:", rows[0][3], "|", rows[-1][3])
sys.stdout.flush()
os._exit(0)