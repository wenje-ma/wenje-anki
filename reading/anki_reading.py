# -*- coding: utf-8 -*-
"""把 reading.tsv 灌进集合, 走 mdmath 笔记类型, 一本书一个牌组.

十一本平铺在 `读书` 下 (`读书::java`, `读书::ed4dse`), 不按精读通读再分一层: 强度分区写在
`reading/README.md` 里给人看, 牌组只负责每天发一张. 每层新卡上限 1 张, 一天见面一次.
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
PRESET = ("读书-日读", 1)
OLD_PRESETS = ("读书-精读", "读书-通读")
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


def make_preset(col, base_deck, name, per_day):
  conf = col.decks.config_dict_for_deck_id(col.decks.id_for_name(base_deck))
  conf.pop("id", None)
  conf["name"] = name
  conf["new"]["perDay"] = per_day
  cid = next((c["id"] for c in col.decks.all_config() if c["name"] == name), None)
  if cid is None:
    return col.decks.add_config_returning_id(name, conf)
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

  for deck in want:
    name, per_day = PRESET
    cid = make_preset(col, deck, name, per_day)
    col.decks.set_config_id_for_deck_dict(col.decks.get(col.decks.id_for_name(deck)), cid)
  for c in [c for c in col.decks.all_config() if c["name"] == EMPTY]:
    col.decks.remove_config(c["id"])
  used = {col.decks.config_dict_for_deck_id(n.id)["name"] for n in col.decks.all_names_and_ids()}
  for c in [c for c in col.decks.all_config()
            if c["name"] in OLD_PRESETS and c["name"] not in used]:
    col.decks.remove_config(c["id"])

  for deck in want:
    n = len(col.find_cards('deck:"%s"' % deck))
    print(f"{deck:16s} {n:4d} 张")
  def walk(node, depth=0):
    for g in node.children:
      if depth:
        print(f"NEW_IN {'  ' * (depth - 1)}{g.name:24s} {g.new_count}")
      walk(g, depth + 1)
  for child in col.sched.deck_due_tree().children:
    if child.name == "读书":
      walk(child)
  col.close()
  print("DONE")


if __name__ == "__main__":
  main()