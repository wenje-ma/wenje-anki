# -*- coding: utf-8 -*-
"""把库里的卡面统一刷成带语法着色的内联 HTML, 并把 tsv 回写成库里的现状.

用法:
  python apply_hl.py --check     只统计, 不写库
  python apply_hl.py --apply     备份 -> 逐条重写 -> 复查
  python apply_hl.py --apply --sync-tsv   顺带回写 topology/*.tsv

Anki 开着时拒绝执行 (库被占用, 写完会被内存里的旧值盖回去).
"""
from __future__ import annotations

import argparse
import glob
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import time

import anki_hl

APP = r"D:\Anki\Anki.exe"
ROOT = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1"
COLL = os.path.join(ROOT, "collection.anki2")
BACKUP = os.path.join(ROOT, "backups")
TSV = r"D:\wenje-ma\wenje-anki\topology"

MARKUP = re.compile(r"\$|\*\*|`|^#{1,6} |\\[A-Za-z]", re.M)


def running() -> bool:
  out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq Anki.exe"],
                       capture_output=True, text=True, errors="replace").stdout
  return "Anki.exe" in out


def backup() -> str:
  os.makedirs(BACKUP, exist_ok=True)
  dst = os.path.join(BACKUP, f"collection-before-hl-{time.strftime('%Y%m%d-%H%M')}.anki2")
  shutil.copy2(COLL, dst)
  return dst


def convert(dry: bool) -> None:
  con = sqlite3.connect(COLL)
  con.execute("pragma journal_mode=wal")
  notes = con.execute("select id, flds, tags from notes").fetchall()
  todo, skip = [], 0
  for nid, flds, tags in notes:
    if "书写" in (tags or ""):
      skip += 1          # 用户手做的书写卡已经是这个样式, 不动
      continue
    fields = flds.split("\x1f")
    if not any(MARKUP.search(anki_hl.unhtml(f)) for f in fields):
      continue
    todo.append((nid, "\x1f".join(anki_hl.render(anki_hl.unhtml(f)) for f in fields)))
  print(f"待改 {len(todo)} / {len(notes)} 张 (跳过书写卡 {skip})")
  if dry:
    return
  now = int(time.time())
  con.executemany("update notes set flds=?, mod=? where id=?", [(f, now, i) for i, f in todo])
  con.commit()
  con.close()


def verify() -> None:
  con = sqlite3.connect(f"file:{COLL}?mode=ro", uri=True)
  bad, total = [], 0
  for nid, flds in con.execute("select id, flds from notes").fetchall():
    for f in flds.split("\x1f"):
      total += 1
      txt = anki_hl.unhtml(f)
      if '=""' in f or "<span" in txt or "<div" in txt or "<br" in txt:
        bad.append(nid)
  print(f"复查 {total} 个字段, 异常 {len(set(bad))} 条 {sorted(set(bad))[:8]}")


def sync_tsv() -> None:
  con = sqlite3.connect(f"file:{COLL}?mode=ro", uri=True)
  did = dict((n, i) for i, n in con.execute("select id, name from decks"))["拓扑"]
  rows = con.execute("""select n.flds, n.tags from cards c join notes n on c.nid=n.id
                        where c.did=? order by n.id""", (did,)).fetchall()
  groups = {"writing": [], "cards": []}
  for flds, tags in rows:
    g = "writing" if "书写" in tags else "cards"
    groups[g].append([*flds.split("\x1f")[:2], tags.strip()])
  for name, data in groups.items():
    path = os.path.join(TSV, f"{name}.tsv")
    with open(path, "w", encoding="utf-8", newline="") as f:
      f.write("正面\t背面\t标签\n")
      for r in data:
        f.write("\t".join(x.replace("\n", "\\n") for x in r) + "\n")
    print(f"{name}.tsv 回写 {len(data)} 行")


def main() -> None:
  ap = argparse.ArgumentParser()
  ap.add_argument("--check", action="store_true")
  ap.add_argument("--apply", action="store_true")
  ap.add_argument("--sync-tsv", action="store_true")
  a = ap.parse_args()
  if a.check:
    convert(dry=True)
    return
  if not a.apply:
    ap.print_help()
    return
  if running():
    sys.exit("Anki 还开着, 先退出再跑")
  print("备份 ->", backup())
  convert(dry=False)
  verify()
  if a.sync_tsv:
    sync_tsv()


if __name__ == "__main__":
  main()