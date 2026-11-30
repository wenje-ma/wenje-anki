import csv
import re
import sqlite3
import sys

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

sys.stdout.reconfigure(encoding="utf-8")

ROOT = r"D:\wenje-ma\wenje-anki\vocabulary"
DATA = ROOT + r"\data"
COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "NGSL+NAWL"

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

AFMT = '{{FrontSide}}<hr id=answer>{{Answer}}{{hint:Chinese}}'

PH_RE = re.compile(r'<div class="ph">(.*?)</div>')
SRC_RE = re.compile(r'<div class="src">(.*?)</div>')


def load_ngsl_defs():
  d = {}
  with open(DATA + r"\NGSL_12_def_en.tsv", encoding="utf-8", newline="") as f:
    for line in f:
      parts = line.rstrip("\n").split("\t")
      if len(parts) >= 1 and parts[0].strip():
        d[parts[0].strip().lower()] = (parts[1].strip() if len(parts) > 1 else "", "")
  return d


def load_nawl_defs():
  d = {}
  with open(DATA + r"\NAWL_12_def_en.csv", encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f):
      w = (r.get("Meanings") or "").strip().lower()
      if w:
        d[w] = ((r.get("English Definition") or "").strip(), (r.get("POS") or "").strip())
  return d


def cn_of(db, word):
  for key in (word.lower(), word.lower().replace("-", " ")):
    row = db.execute("select translation, pos, definition, phonetic from entries where word = ?", (key,)).fetchone()
    if row:
      return row
  return None


def main():
  col = Collection(COLL)
  mm = col.models
  nt = mm.by_name(DECK)
  if "Chinese" not in [f["name"] for f in nt["flds"]]:
    mm.add_field(nt, mm.new_field("Chinese"))
    print("FIELD_ADDED Chinese")
  nt = mm.by_name(DECK)
  nt["tmpls"][0]["afmt"] = AFMT
  nt["css"] = CSS
  mm.update(nt)

  ngsl = load_ngsl_defs()
  nawl = load_nawl_defs()
  db = sqlite3.connect(DATA + r"\ecdict.sqlite")

  nids = col.find_notes(f'deck:"{DECK}"')
  done, no_en = 0, []
  tsv_rows = []
  for nid in nids:
    n = col.get_note(nid)
    w = n["Word"].strip()
    key = w.lower()
    old = n["Answer"]
    phon = PH_RE.search(old)
    src = SRC_RE.search(old)
    phon = phon.group(1) if phon else ""
    label = src.group(1) if src else ""
    row = cn_of(db, key)
    cn_text = (row[0] or "").strip() if row else ""
    cn_pos = (row[1] or "").strip() if row else ""
    ecdict_en = (row[2] or "").strip() if row else ""
    ecdict_phon = (row[3] or "").strip() if row else ""
    if not phon and ecdict_phon:
      phon = f"/{ecdict_phon}/"
    if key in ngsl:
      en, pos = ngsl[key]
    elif key in nawl:
      en, pos = nawl[key]
    else:
      en, pos = ecdict_en.splitlines()[0] if ecdict_en else "", ""
    if not en:
      no_en.append(w)
      en = ecdict_en.splitlines()[0] if ecdict_en else ""
    pos = pos or cn_pos
    seg = []
    if phon:
      seg.append(f'<div class="ph">{phon}</div>')
    seg.append(f'<div class="def">{en}</div>')
    meta = "  ·  ".join(x for x in (pos, label) if x)
    if meta:
      seg.append(f'<div class="src">{meta}</div>')
    n["Answer"] = "".join(seg)
    cn_lines = [x.strip() for x in (cn_text.replace("\\n", "\n")).splitlines() if x.strip()][:3]
    n["Chinese"] = "<br>".join(cn_lines)
    col.update_note(n)
    tsv_rows.append((w, n["Answer"], n["Chinese"], " ".join(n.tags)))
    done += 1
    if done % 500 == 0:
      print(f"...{done}", flush=True)

  with open(ROOT + r"\ngsl_nawl.tsv", "w", encoding="utf-8", newline="") as f:
    for front, back, cn, tags in tsv_rows:
      f.write("\t".join(s.replace("\t", " ").replace("\r", " ").replace("\n", " ")
                        for s in (front, back, cn, tags)) + "\n")

  print(f"UPDATED {done}  NO_EN {len(no_en)}")
  if no_en:
    print("no_en:", ", ".join(no_en[:40]))
  db.close()
  col.close()
  print("DONE")


if __name__ == "__main__":
  main()
