import csv
import sys

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

sys.stdout.reconfigure(encoding="utf-8")

ROOT = __file__.rsplit("\\", 1)[0]
COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
LIMIT = 150

with open(ROOT + r"\data\NGSL_12_stats.csv", encoding="utf-8-sig", newline="") as f:
  rows = list(csv.DictReader(f))
target = {r["Lemma"].strip().lower() for r in rows if int(r["SFI Rank"]) <= LIMIT}

col = Collection(COLL)
nids = col.find_notes('deck:"NGSL+NAWL"')
cids, hit = [], 0
for nid in nids:
  n = col.get_note(nid)
  if n["Word"].strip().lower() in target:
    hit += 1
    cids.extend(col.find_cards(f"nid:{nid}"))
col.sched.suspend_cards(cids)
col.save()
print("SUSPENDED_CARDS", len(cids), "NOTES", hit, "OF_TOTAL", len(nids))
col.close()
