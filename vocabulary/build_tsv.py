import csv
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
DB = DATA / "ecdict.sqlite"
OUT = ROOT / "ngsl_nawl.tsv"

COLS = "word,phonetic,definition,translation,pos,collins,oxford,tag,bnc,frq"
FIELDS = ["word", "phonetic", "definition", "translation", "pos",
          "collins", "oxford", "tag", "bnc", "frq"]


def load_csv(path):
  with open(path, encoding="utf-8-sig", newline="") as f:
    return list(csv.DictReader(f))


def load_ngsl():
  out = []
  for r in load_csv(DATA / "NGSL_12_stats.csv"):
    w = (r.get("Lemma") or "").strip()
    if not w:
      continue
    out.append({"word": w, "rank": int(r["SFI Rank"]), "src": "NGSL", "band": ""})
  return out


def load_nawl():
  out = []
  for r in load_csv(DATA / "NAWL_12_stats.csv"):
    w = (r.get("Word") or "").strip()
    if not w:
      continue
    out.append({"word": w, "rank": int(r["Rank"]), "src": "NAWL",
                "band": (r.get("Band") or "").strip()})
  return out


def load_sup():
  words = []
  for line in (DATA / "SUP_lemmatized.csv").read_text(encoding="utf-8-sig").splitlines():
    parts = next(csv.reader([line]))
    if parts and parts[0].strip():
      words.append(parts[0].strip())
  return [{"word": w, "rank": 0, "src": "NGSL-SUP", "band": ""} for w in words]


def strip_morph(w):
  for suf in ("ies", "es", "s", "ing", "ed", "est", "er", "ly"):
    if w.endswith(suf) and len(w) > len(suf) + 3:
      return w[: -len(suf)]
  return None


def fetch(db, key):
  row = db.execute(f"select {COLS} from entries where word = ?", (key,)).fetchone()
  if row:
    return dict(zip(FIELDS, row))
  row = db.execute(f"select {COLS} from entries where sw = ?", (key,)).fetchone()
  if row:
    return dict(zip(FIELDS, row))
  return None


def lookup(db, word):
  key = word.strip().lower()
  hit = fetch(db, key)
  if hit:
    return hit
  hit = fetch(db, key.replace("-", " "))
  if hit:
    return hit
  base = strip_morph(key)
  if base:
    for cand in (base, base + "e", base + base[-1]):
      hit = fetch(db, cand)
      if hit:
        return hit
  return None


def join_cn(tr):
  if not tr:
    return ""
  lines = [x.strip() for x in tr.replace("\\n", "\n").splitlines() if x.strip()]
  return "<br>".join(lines[:3])


def first_en(df):
  if not df:
    return ""
  line = df.replace("\\n", "\n").splitlines()[0].strip()
  return line[:158] + "..." if len(line) > 160 else line


def src_label(item):
  if item["src"] == "NGSL":
    seg = (item["rank"] - 1) // 1000 + 1
    return f"NGSL 1.2 #{item['rank']}  top {seg}k"
  if item["src"] == "NAWL":
    return f"NAWL 1.2 #{item['rank']}  band {item['band']}"
  return "NGSL supplementary"


def build():
  items = load_ngsl() + load_nawl() + load_sup()
  seen, uniq = set(), []
  for it in items:
    k = it["word"].strip().lower()
    if k in seen:
      continue
    seen.add(k)
    uniq.append(it)
  uniq.sort(key=lambda x: ({"NGSL": 0, "NAWL": 1, "NGSL-SUP": 2}[x["src"]], x["rank"]))
  db = sqlite3.connect(DB)
  rows, miss = [], []
  for it in uniq:
    hit = lookup(db, it["word"])
    if not hit:
      miss.append(it["word"])
      phon = cn = en = pos = ""
    else:
      p = (hit["phonetic"] or "").strip()
      phon = f"/{p}/" if p else ""
      cn = join_cn(hit["translation"])
      en = first_en(hit["definition"])
      pos = (hit["pos"] or "").strip()
    tags = []
    if it["src"] == "NGSL":
      tags = ["NGSL", f"ngsl-{(it['rank'] - 1) // 1000 + 1}k"]
    elif it["src"] == "NAWL":
      tags = ["NAWL", f"nawl-b{it['band']}"]
    else:
      tags = ["NGSL-SUP"]
    seg = []
    if phon:
      seg.append(f'<div class="ph">{phon}</div>')
    body = cn or "(no translation)"
    if pos:
      body = f'<span class="pos">{pos}</span> {body}'
    seg.append(f'<div class="cn">{body}</div>')
    if en:
      seg.append(f'<div class="en">{en}</div>')
    seg.append(f'<div class="src">{src_label(it)}</div>')
    rows.append((it["word"], "".join(seg), " ".join(tags)))
  db.close()
  with open(OUT, "w", encoding="utf-8", newline="") as f:
    for front, back, tags in rows:
      f.write("\t".join(s.replace("\t", " ").replace("\r", " ").replace("\n", " ")
                        for s in (front, back, tags)) + "\n")
  print(f"total={len(rows)} missing={len(miss)}")
  if miss:
    print("miss:", " | ".join(miss[:60]))
  return rows


if __name__ == "__main__":
  build()
