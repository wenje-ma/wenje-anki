import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRCS = [(ROOT / "ngsl_nawl.tsv", ROOT / "wordlist.txt"),
        (ROOT / "extension.tsv", ROOT / "wordlist_ext.txt")]

PH = re.compile(r'<div class="ph">(.*?)</div>')
TAG = re.compile(r"<[^>]+>")


def clean_cn(cn):
  cn = cn.replace("<br>", "; ").replace("<br/>", "; ")
  cn = TAG.sub("", cn)
  cn = cn.replace("\\r", " ").replace("\\n", " ")
  cut = cn.find("[")
  if cut > 0:
    cn = cn[:cut]
  parts = [x.strip(" .;,") for x in cn.split(";")]
  parts = [x for x in parts if x]
  seen, uniq = set(), []
  for p in parts:
    k = p.lower()
    if k not in seen:
      seen.add(k)
      uniq.append(p)
  return "; ".join(uniq[:4])


def load(src):
  rows = []
  with open(src, encoding="utf-8", newline="") as f:
    for row in csv.reader(f, delimiter="\t"):
      if len(row) < 3:
        continue
      m = PH.search(row[1])
      phon = TAG.sub("", m.group(1)).strip() if m else ""
      rows.append({"word": row[0], "phon": phon, "cn": clean_cn(row[2])})
  return rows


def main():
  for src, out in SRCS:
    rows = load(src)
    write(rows, out)


def write(rows, out):
  width = len(str(len(rows)))
  with open(out, "w", encoding="utf-8", newline="") as f:
    for i, r in enumerate(rows, 1):
      parts = [str(i).rjust(width), r["word"]]
      if r["phon"]:
        parts.append(r["phon"])
      if r["cn"]:
        parts.append(r["cn"])
      f.write("  ".join(parts) + "\n")
  print(f"{len(rows)} words -> {out}")


if __name__ == "__main__":
  main()
