# -*- coding: utf-8 -*-
"""按"考试只在度量空间出题"删掉一般拓扑空间的反例卡.

每条规则给 (标签, 正面关键字), 关键字必须在 拓扑 牌组里唯一命中一张卡.
默认 dry-run 只打印; 传 --apply 才真删, 并重写 cards.tsv.
"""
import csv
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

# (理由, 标签, 正面关键字)
RULES = [
    ("{0,1} 上四种拓扑", "topo::1", "列出全部拓扑"),
    ("下限拓扑的基", "topo::1", "某拓扑的基"),
    ("R_l 与 R 的恒同映射", "topo::1", "恒同映射"),
    ("余有限拓扑的收敛", "topo::1", "收敛到哪些点"),
    ("字典序拓扑 I_o^2", "topo::1", "字典序拓扑"),
    ("余可数拓扑的闭包", "topo::1", "闭集是哪些"),
    ("R_l 中的收敛", "topo::1", "基为"),
    ("Furstenberg 有限集不开", "topo::1", "非空有限集"),
    ("Bing sticky foot", "topo::2", "Bing sticky foot"),
    ("Sierpinski 空间", "topo::2", "道路连通吗"),
    ("Tychonoff 证 [0,1] 紧", "topo::3", "Tychonoff 定理证明"),
    ("van der Waerden", "topo::3", "van der Waerden 定理说的是什么"),
    ("Szemeredi / Green-Tao", "topo::3", "Szemerédi 定理与素数情形"),
    ("Furstenberg 拓扑版", "topo::3", "Furstenberg 对 van der Waerden"),
    ("Tychonoff + vdW 两步", "topo::3", "两步骨架"),
]


def main():
  apply = "--apply" in sys.argv
  col = Collection(COLL)
  did = col.decks.id_for_name(DECK)
  notes = {nid: col.get_note(nid) for nid in col.find_notes(f'deck:"{DECK}"')}

  hits = {}
  bad = []
  for why, tag, key in RULES:
    found = [nid for nid, n in notes.items() if key in n["Front"]]
    if len(found) != 1:
      bad.append((key, len(found)))
      continue
    nid = found[0]
    if nid in hits:
      bad.append((key, "重复命中同一张"))
      continue
    hits[nid] = (why, tag, key)

  print(f"删除候选 {len(hits)} 张 / 现有 {len(notes)} 张")
  for nid, (why, tag, key) in sorted(hits.items(), key=lambda kv: (kv[1][1], kv[0])):
    n = notes[nid]
    print(f"  {nid} {tag} {why} | {n['Front'][:40]}")

  if bad:
    print("规则异常:")
    for key, cnt in bad:
      print(f"  {key}: {cnt}")
    col.close()
    sys.exit("规则未全部唯一命中, 未删除")

  if not apply:
    print("DRY-RUN, 未改动")
    col.close()
    return

  col.remove_notes(list(hits))
  print(f"DELETED {len(hits)}")

  # 回写 cards.tsv
  rows = []
  for nid in sorted(col.find_notes(f'deck:"{DECK}"')):
    n = col.get_note(nid)
    tag = " ".join(sorted(n.tags))
    rows.append((tag, nid, [n["Front"], n["Back"], tag]))
  col.close()
  rows.sort(key=lambda r: (r[0], r[1]))
  with open(TSV, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["正面", "背面", "标签"])
    for _, _, fields in rows:
      w.writerow([x.replace("\r", "").replace("\n", "\\n") for x in fields])
  print(f"剩余 {len(rows)} 张, cards.tsv 已更新")


if __name__ == "__main__":
  main()