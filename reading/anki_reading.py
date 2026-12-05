# -*- coding: utf-8 -*-
"""把 reading.tsv 灌进集合, 走 mdmath 笔记类型, 一个槽一个牌组.

牌组就是队列: 读书::精读 里依次是当前该读的精读书, 一本读完的尾巴直接接下一本的
开头, 不再按书分牌组 —— 牌组数量就是同时进行的进度条数. 卡顺序 = 读书顺序.
整批重建; 旧卡进过复习就拒绝动手, 除非加 --force.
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
NOTETYPE = "mdmath"
PRESET = "读书"
EMPTY = "读书-停"
PARENT = "读书::"


def unesc(s):
  return s.replace("\\\\", "\0").replace("\\n", "\n").replace("\0", "\\")


def read_tsv():
  rows = []
  with open(TSV, encoding="utf-8", newline="") as f:
    for line in f:
      line = line.rstrip("\n")
      if not line or line.startswith("正面"):
        continue
      rows.append([unesc(c) for c in line.split("\t")])
  return rows


def make_preset(col):
  conf = col.decks.config_dict_for_deck_id(col.decks.id_for_name(PARENT + "精读"))
  conf.pop("id", None)
  conf["name"] = PRESET
  conf["new"]["perDay"] = 1
  cid = next((c["id"] for c in col.decks.all_config() if c["name"] == PRESET), None)
  if cid is None:
    return col.decks.add_config_returning_id(PRESET, conf)
  conf["id"] = cid
  col.decks.update_config(conf)
  return cid


def main():
  col = Collection(COLL)
  nt = col.models.by_name(NOTETYPE)
  if nt is None:
    col.close()
    sys.exit(f"缺笔记类型 {NOTETYPE}")

  want = {}
  for front, back, tags, deck in read_tsv():
    want.setdefault(deck, []).append((front, back, [t for t in tags.split() if t]))

  old = [n for n in col.decks.all_names_and_ids() if n.name.startswith(PARENT)]
  reviewed = [n.name for n in old if col.find_cards('deck:"%s" -is:new' % n.name)]
  if reviewed and "--force" not in sys.argv:
    col.close()
    sys.exit("已有复习记录: " + ", ".join(reviewed) + ", 加 --force 才重建")
  for n in old:
    col.decks.remove([n.id])

  for deck in want:
    if col.decks.id_for_name(deck) is None:
      col.decks.add_normal_deck_with_name(deck)
  for deck, items in want.items():
    did = col.decks.id_for_name(deck)
    for front, back, tags in items:
      note = col.new_note(nt)
      note["Front"] = front
      note["Back"] = back
      note.tags = tags
      col.add_note(note, did)

  cid = make_preset(col)
  for deck in want:
    col.decks.set_config_id_for_deck_dict(col.decks.get(col.decks.id_for_name(deck)), cid)
  for c in [c for c in col.decks.all_config() if c["name"] == EMPTY]:
    col.decks.remove_config(c["id"])

  for deck in want:
    n = len(col.find_cards('deck:"%s"' % deck))
    print(f"{deck:16s} {n:4d} 张")
  for child in col.sched.deck_due_tree().children:
    if child.name == "读书":
      for g in child.children:
        print(f"NEW_IN {g.name:16s} {g.new_count}")
  col.close()
  print("DONE")


if __name__ == "__main__":
  main()