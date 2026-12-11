# -*- coding: utf-8 -*-
"""把 cards_ch34.py 的 23 张知识点卡灌进 泛函分析, 并按章排新卡.

正面去重: 已存在则更新背面与 tag. 新卡顺序 = 章 -> 节 -> (知识点, 题卡).
不带 --apply 只报告.
"""
import importlib.util
import os
import re
import sys

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki  # noqa: E402

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection  # noqa: E402

COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "泛函分析"
NOTETYPE = "mdmath"
MODULE = r"D:\Documents\wenje-anki\fa\cards_ch34.py"
APPLY = "--apply" in sys.argv or os.environ.get("KP34_APPLY") == "1"


def load_cards():
  spec = importlib.util.spec_from_file_location("cards_ch34", MODULE)
  mod = importlib.util.module_from_spec(spec)
  spec.loader.exec_module(mod)
  return mod.CARDS


def key_of(note):
  """(章, 节, 0 知识点 / 1 题卡)"""
  for t in note.tags:
    m = re.match(r"faq::kp(\d)\.(\d+)", t)
    if m:
      return int(m.group(1)), int(m.group(2)), 0
  for t in note.tags:
    m = re.match(r"faq::hw(\d+)", t)
    if m:
      return 0, 0, 1
  return 9, 9, 9


def main():
  cards = load_cards()
  col = Collection(COLL)
  nt = col.models.by_name(NOTETYPE)
  if nt is None:
    print("缺笔记类型", NOTETYPE)
    os._exit(1)
  did = col.decks.id(DECK)
  index = {}
  for nid in col.find_notes(""):
    index[col.get_note(nid)["Front"]] = nid

  added = updated = 0
  new_ids = []
  for front, back, tag in cards:
    nid = index.get(front)
    if nid is None:
      if not APPLY:
        new_ids.append(None)
        continue
      note = col.new_note(nt)
      note["Front"] = front
      note["Back"] = back
      note.tags = [tag]
      col.add_note(note, did)
      index[front] = note.id
      added += 1
      new_ids.append(note.id)
    else:
      if not APPLY:
        continue
      note = col.get_note(nid)
      if note["Back"] != back or list(note.tags) != [tag]:
        note["Back"] = back
        note.tags = [tag]
        col.update_note(note)
        updated += 1
  print(f"新增 {added} 更新 {updated} 模块内 {len(cards)} 张 (apply={APPLY})")

  if not APPLY:
    col.close()
    return

  # 按章重排新卡: 只动未暂停的新卡, 暂停中的题卡不碰
  rows = []
  for cid in col.db.list(
      "select id from cards where did=? and type=0 and queue=0", did):
    card = col.get_card(cid)
    note = card.note()
    rows.append((key_of(note), note.id, cid, note["Front"][:26]))
  rows.sort(key=lambda r: (r[0], r[1]))
  print("新卡合计", len(rows))
  ch = {}
  for k, _, _, _ in rows:
    ch[k[0]] = ch.get(k[0], 0) + 1
  print("章分布", dict(sorted(ch.items())))
  col.sched.reposition_new_cards([r[2] for r in rows], 0, 1, False, False)
  print("--- 重排后前 12 张 ---")
  for k, nid, cid, front in rows[:12]:
    print(" ", k, front)
  col.close()


if __name__ == "__main__":
  main()
  sys.stdout.flush()
  os._exit(0)