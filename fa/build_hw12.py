# -*- coding: utf-8 -*-
"""建第 12 周八张题卡并立即暂停.

正面去重; 新卡落在新卡队列末尾, 建完即 queue=-1, 不动已排好的 32 张知识点.
不带 --apply 只报告.
"""
import importlib.util
import os
import sys

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki  # noqa: E402

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection  # noqa: E402

COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "泛函分析"
NOTETYPE = "mdmath"
MODULE = r"D:\Documents\wenje-anki\fa\cards_hw12.py"
APPLY = "--apply" in sys.argv or os.environ.get("HW12_APPLY") == "1"


def main():
  spec = importlib.util.spec_from_file_location("cards_hw12", MODULE)
  mod = importlib.util.module_from_spec(spec)
  spec.loader.exec_module(mod)
  cards = mod.CARDS

  col = Collection(COLL)
  nt = col.models.by_name(NOTETYPE)
  did = col.decks.id(DECK)
  index = {col.get_note(nid)["Front"]: nid for nid in col.find_notes("")}

  added = 0
  cids = []
  for front, back, tag in cards:
    nid = index.get(front)
    if nid is not None:
      print("已存在, 跳过:", front[:40])
      continue
    if not APPLY:
      print("待建:", front[:60])
      continue
    note = col.new_note(nt)
    note["Front"] = front
    note["Back"] = back
    note.tags = [tag]
    col.add_note(note, did)
    added += 1
    cids.extend(c.id for c in note.cards())

  if APPLY and cids:
    col.sched.suspend_cards(cids)
    print("新增", added, "张并暂停", len(cids), "张")

  rows = col.db.scalar(
      "select count(*) from cards where did=? and type=0 and queue=0", did)
  sus = col.db.scalar(
      "select count(*) from cards where did=? and queue=-1", did)
  tot = col.db.scalar("select count(*) from cards where did=?", did)
  print(f"牌组: 总 {tot}, 新卡(可学) {rows}, 暂停 {sus}")
  col.close()


if __name__ == "__main__":
  main()
  sys.stdout.flush()
  os._exit(0)