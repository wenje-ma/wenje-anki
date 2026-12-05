# -*- coding: utf-8 -*-
"""把集合里 拓扑 牌组的现状回写 cards.tsv.

卡面措辞以库为唯一真相: 在 Anki 里改过卡面, 批量加删改之前先跑这个,
再在回写后的文件上动手. 字段与 cards.tsv 一致 (正面, 背面, 标签),
按标签分桶, 桶内按 note id 排序, 保队列顺序. 只读集合, 不写库.
"""
import sys
from pathlib import Path

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki"]
import anki

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

ROOT = Path(__file__).resolve().parent
TSV = ROOT / "cards.tsv"
COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "拓扑"


def esc(s):
  return s.replace("\r", "").replace("\n", "\\n")


def main():
  col = Collection(sys.argv[1] if len(sys.argv) > 1 else COLL)
  did = col.decks.id_for_name(DECK)
  rows = []
  for nid in sorted(col.find_notes(f'deck:"{DECK}"')):
    note = col.get_note(nid)
    tag = " ".join(sorted(note.tags))
    rows.append((tag, nid, [note["Front"], note["Back"], tag]))
  col.close()

  rows.sort(key=lambda r: (r[0], r[1]))
  with open(TSV, "w", encoding="utf-8", newline="") as f:
    f.write("正面\t背面\t标签\n")
    for _, _, fields in rows:
      f.write("\t".join(esc(x) for x in fields) + "\n")
  buckets = {}
  for tag, _, _ in rows:
    buckets[tag] = buckets.get(tag, 0) + 1
  print(f"WROTE {len(rows)} -> {TSV}")
  for tag in sorted(buckets):
    print(f"  {tag:12s} {buckets[tag]:3d}")


if __name__ == "__main__":
  main()