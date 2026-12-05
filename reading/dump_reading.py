# -*- coding: utf-8 -*-
"""把集合里 读书:: 下所有卡的现状回写 reading.tsv.

卡面措辞以库为唯一真相: 在 Anki 里改过卡面, 批量删改或改标签之前, 先跑这个,
再在回写后的文件上动手. 字段与 reading.tsv 一致 (正面, 背面, 标签, 牌组名),
按牌组名与 note id 排序, 保队列顺序. 只读集合, 不写库.
"""
import sys
from pathlib import Path

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki"]
import anki

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

ROOT = Path(__file__).resolve().parent
TSV = ROOT / "reading.tsv"
COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
PREFIX = "读书::"


def esc(s):
  return s.replace("\\", "\\\\").replace("\n", "\\n")


def main():
  col = Collection(COLL)
  decks = sorted(n.name for n in col.decks.all_names_and_ids() if n.name.startswith(PREFIX))
  rows = []
  for deck in decks:
    for nid in sorted(col.find_notes('deck:"%s"' % deck)):
      note = col.get_note(nid)
      rows.append([note["Front"], note["Back"], " ".join(note.tags), deck])
    print(f"{deck:24s} {sum(1 for r in rows if r[3] == deck)}")
  col.close()

  with open(TSV, "w", encoding="utf-8", newline="") as f:
    f.write("正面\t背面\t标签\t牌组名\n")
    for r in rows:
      f.write("\t".join(esc(x) for x in r) + "\n")
  print(f"WROTE {len(rows)} -> {TSV}")


if __name__ == "__main__":
  main()