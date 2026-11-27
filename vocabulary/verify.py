import sys

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

sys.stdout.reconfigure(encoding="utf-8")

PATH = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(PATH)
nt = col.models.by_name("NGSL+NAWL")
print("FIELDS", [f["name"] for f in nt["flds"]])
print("TMPL_QFMT", nt["tmpls"][0]["qfmt"])
nids = col.find_notes('deck:"NGSL+NAWL"')
print("NOTES", len(nids))
for i in (0, 2799, 2810, len(nids) - 1):
  n = col.get_note(nids[i])
  print(f"--- note {i} ---")
  print("WORD:", n["Word"])
  print("ANSWER:", n["Answer"])
  print("TAGS:", n.tags)
cards = col.find_cards('deck:"NGSL+NAWL"')
print("CARDS", len(cards))
tree = col.sched.deck_due_tree()


def walk(node, depth=0):
  print("  " * depth + f"{node.name}: new={node.new_count} rev={node.review_count} cards={node.card_count}")
  for ch in node.children:
    walk(ch, depth + 1)


walk(tree)
col.close()
