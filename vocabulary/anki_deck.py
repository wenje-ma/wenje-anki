import csv
import sys
from pathlib import Path

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki"]
import anki

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

ROOT = Path(__file__).resolve().parent
TSV = ROOT / "ngsl_nawl.tsv"
COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "NGSL+NAWL"
FIELDS = ["Word", "Answer", "Chinese"]

CSS = """.card {
  font-family: "Segoe UI", "Microsoft YaHei", sans-serif;
  font-size: 22px;
  text-align: center;
  color: #222;
  background: #fff;
}
.ph { color: #6b7280; font-size: 15px; margin-top: 6px; }
.def { margin-top: 14px; line-height: 1.6; text-align: left; }
.src { color: #9aa0a6; font-size: 12px; margin-top: 16px; }
.hint { color: #9c3b58; font-size: 15px; }
"""

QFORMAT = "{{Word}}"
AFORMAT = "{{FrontSide}}<hr id=answer>{{Answer}}{{hint:Chinese}}"


def ensure_notetype(col):
  mm = col.models
  nt = mm.by_name(DECK)
  if not nt:
    nt = mm.new(DECK)
    for name in FIELDS:
      mm.add_field(nt, mm.new_field(name))
    mm.add_template(nt, mm.new_template("Card 1"))
  have = [f["name"] for f in nt["flds"]]
  for name in FIELDS:
    if name not in have:
      mm.add_field(nt, mm.new_field(name))
  nt = mm.by_name(DECK)
  nt["tmpls"][0]["qfmt"] = QFORMAT
  nt["tmpls"][0]["afmt"] = AFORMAT
  nt["css"] = CSS
  mm.update(nt)
  return mm.by_name(DECK)


def ensure_deck(col):
  d = col.decks
  did = d.id_for_name(DECK)
  if did:
    return int(did)
  res = d.add_normal_deck_with_name(DECK)
  return int(res.id) if hasattr(res, "id") else int(res)


def set_limits(col, did):
  d = col.decks
  conf = d.config_dict_for_deck_id(did)
  conf["new"]["perDay"] = 30
  conf["rev"]["perDay"] = 200
  d.update_config(conf)


def read_tsv():
  with open(TSV, encoding="utf-8", newline="") as f:
    for row in csv.reader(f, delimiter="\t"):
      if len(row) >= 4:
        yield row[0], row[1], row[2], row[3]
      elif len(row) == 3:
        yield row[0], row[1], "", row[2]


def suspend_common(col, limit=150):
  path = ROOT / "data" / "NGSL_12_stats.csv"
  with open(path, encoding="utf-8-sig", newline="") as f:
    target = {r["Lemma"].strip().lower() for r in csv.DictReader(f)
              if int(r["SFI Rank"]) <= limit}
  cids = []
  for nid in col.find_notes(f'deck:"{DECK}"'):
    if col.get_note(nid)["Word"].strip().lower() in target:
      cids.extend(col.find_cards(f"nid:{nid}"))
  col.sched.suspend_cards(cids)
  print(f"SUSPENDED {len(cids)} common words")


def main():
  col = Collection(COLL)
  nt = ensure_notetype(col)
  did = ensure_deck(col)
  set_limits(col, did)
  existing = set()
  for nid in col.find_notes(f'deck:"{DECK}"'):
    existing.add(col.get_note(nid)["Word"].strip().lower())
  added = 0
  skipped = 0
  for word, back, cn, tags in read_tsv():
    key = word.strip().lower()
    if key in existing:
      skipped += 1
      continue
    note = col.new_note(nt)
    note["Word"] = word
    note["Answer"] = back
    note["Chinese"] = cn
    note.tags = [t for t in tags.split() if t]
    col.add_note(note, did)
    existing.add(key)
    added += 1
    if added % 500 == 0:
      print(f"...{added}", flush=True)
  suspend_common(col)
  cards = col.find_cards(f'deck:"{DECK}"')
  notes = col.find_notes(f'deck:"{DECK}"')
  print(f"ADDED {added}  SKIPPED {skipped}  CARDS {len(cards)}  NOTES {len(notes)}")
  tree = col.sched.deck_due_tree()
  for child in tree.children:
    if child.name == DECK:
      print(f"NEW_IN_DECK {child.new_count}  REV {child.review_count}")
  col.close()
  print("DONE")


if __name__ == "__main__":
  main()
