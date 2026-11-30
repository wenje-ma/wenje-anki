import csv
import sys

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

sys.stdout.reconfigure(encoding="utf-8")

PATH = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "NGSL+NAWL"
col = Collection(PATH)
nt = col.models.by_name(DECK)
print("FIELDS", [f["name"] for f in nt["flds"]])
print("QFMT", nt["tmpls"][0]["qfmt"])
print("AFMT", nt["tmpls"][0]["afmt"])
nids = col.find_notes(f'deck:"{DECK}"')
print("NOTES", len(nids))
want = {"the", "obtain", "repertoire", "fortunate", "Monday", "descendent"}
shown = set()
for nid in nids:
  n = col.get_note(nid)
  w = n["Word"]
  if w.lower() in want and w.lower() not in shown:
    shown.add(w.lower())
    print(f"--- {w} ---")
    print("ANSWER:", n["Answer"])
    print("CN_HINT:", n["Chinese"])
    print("TAGS:", n.tags)
empty_cn = sum(1 for nid in nids if not col.get_note(nid)["Chinese"].strip())
print("EMPTY_CHINESE", empty_cn)
tree = col.sched.deck_due_tree()
for ch in tree.children:
  print("DECK", ch.name, "new", ch.new_count, "rev", ch.review_count, "learn", ch.learn_count)
col.close()
