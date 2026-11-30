import csv
import sys
from pathlib import Path

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki"]
import anki

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

ROOT = Path(__file__).resolve().parent
TSV = ROOT / "extension.tsv"
COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
NOTETYPE = "en"


def ensure_deck(col, name):
  did = col.decks.id_for_name(name)
  if did:
    return int(did)
  res = col.decks.add_normal_deck_with_name(name)
  return int(res.id) if hasattr(res, "id") else int(res)


def read_tsv():
  with open(TSV, encoding="utf-8", newline="") as f:
    for row in csv.reader(f, delimiter="\t"):
      if len(row) >= 5:
        yield row[0], row[1], row[2], row[3], row[4]


def main():
  col = Collection(COLL)
  nt = col.models.by_name(NOTETYPE)
  decks = sorted({r[4] for r in read_tsv()})
  dids = {name: ensure_deck(col, name) for name in decks}
  existing = set()
  for name in decks:
    for nid in col.find_notes(f'deck:"{name}"'):
      existing.add(col.get_note(nid)["Word"].strip().lower())

  added = {name: 0 for name in decks}
  for word, back, cn, tags, deck in read_tsv():
    key = word.strip().lower()
    if key in existing:
      continue
    note = col.new_note(nt)
    note["Word"] = word
    note["Answer"] = back
    note["Chinese"] = cn
    note.tags = [t for t in tags.split() if t]
    col.add_note(note, dids[deck])
    existing.add(key)
    added[deck] += 1
    if sum(added.values()) % 1000 == 0:
      print("...%d" % sum(added.values()), flush=True)

  for name in decks:
    print("%-24s added %d  notes %d" % (name, added[name], len(col.find_notes(f'deck:"{name}"')))
    )
  col.close()
  print("DONE")


if __name__ == "__main__":
  main()
