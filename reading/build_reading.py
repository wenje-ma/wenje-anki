# -*- coding: utf-8 -*-
"""洗出读书卡 tsv: 正面是本段读哪几页, 起止两句原文用作锚点, 背面是小节与要点.

卡面不出现"第 N 段": 数不清的东西不给, 只给页号与该页第一句, 数错页也找得回来.
十一本每天各一张卡: 一张卡就是这本书当天的量, 段长即日配额 (DAILY), 不是"读完这本再下一本".
ED4DSE 与 Ching 是仅有的两本逐页精读, 分段表写在本文件的常量里; 其余九本技术书读 toturial 的 README, 按通读走.
"""
from pathlib import Path
import re

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
TUT = Path(r"D:\wenje-ma\wenje-codes\toturial")
OUT = ROOT / "reading.tsv"

PDF = {
  "ed4dse": Path(r"D:\wenje-ma\ed4dse\ED4DSE.pdf"),
  "ching": Path(r"D:\wenje-ma\wenje-mc\ChingFDK-2023.pdf"),
  "LippmanSB-2013": TUT / "cpp" / "LippmanSB-2013.pdf",
  "MatthesE-2023": TUT / "py" / "MatthesE-2023.pdf",
  "WickhamH-2023": TUT / "r" / "WickhamH-2023.pdf",
  "BerryK-2026": TUT / "latex" / "BerryK-2026.pdf",
  "EijkhoutV-2007": TUT / "latex" / "EijkhoutV-2007.pdf",
  "AvigadJ-2026": TUT / "lean" / "AvigadJ-2026.pdf",
  "ChaconS-2014": TUT / "git" / "ChaconS-2014.pdf",
  "RobbinsJN-2025": TUT / "html" / "RobbinsJN-2025.pdf",
  "HorstmannCS-2024": TUT / "java" / "HorstmannCS-2024.pdf",
}

ED4DSE = [
  ("Preface", "Pref", 12, 13),
  ("Ch1 Experiments", "Ch1", 16, 22),
  ("Ch2 Modeling Techniques", "Ch2", 23, 49),
  ("Ch3 Model-based Designs", "Ch3", 52, 59),
  ("Ch4 Space-filling Designs", "Ch4", 60, 101),
  ("Ch5 Representative Points", "Ch5", 102, 123),
  ("Ch6 Screening Designs", "Ch6", 124, 139),
  ("Ch7 Sequential Designs", "Ch7", 140, 153),
  ("Ch8 Fractional Factorial Designs", "Ch8", 156, 176),
  ("Ch9 Model Calibration", "Ch9", 177, 195),
  ("Ch10 Data Subsampling", "Ch10", 198, 208),
  ("Ch11 Data Analysis", "Ch11", 209, 217),
]

CHING = [
  ("Intro 导论", "Intro", 11, 16),
  ("Ch1 Primary Elements", "Ch1", 17, 48),
  ("Ch2 Form", "Ch2", 49, 132),
  ("Ch3 Form & Space", "Ch3", 133, 236),
  ("Ch4 Organization", "Ch4", 237, 294),
  ("Ch5 Circulation", "Ch5", 295, 350),
  ("Ch6 Proportion & Scale", "Ch6", 351, 396),
  ("Ch7 Principles", "Ch7", 397, 471),
  ("Conclusion 结语", "Concl", 472, 472),
]

DAILY = {
  "ed4dse": 7, "ching": 8,
  "HorstmannCS-2024": 7, "RobbinsJN-2025": 5, "LippmanSB-2013": 4,
  "WickhamH-2023": 4, "ChaconS-2014": 4, "MatthesE-2023": 3,
  "EijkhoutV-2007": 3, "AvigadJ-2026": 3, "BerryK-2026": 2,
}

BOOKS = {
  "LippmanSB-2013": ("C++ Primer", "cpp"),
  "MatthesE-2023": ("Python Crash Course", "py"),
  "WickhamH-2023": ("R for Data Science", "r"),
  "BerryK-2026": ("LaTeX2e 参考手册", "latex-berry"),
  "EijkhoutV-2007": ("TeX by Topic", "latex-eijkhout"),
  "AvigadJ-2026": ("Theorem Proving in Lean 4", "lean"),
  "ChaconS-2014": ("Pro Git", "git"),
  "RobbinsJN-2025": ("Learning Web Design", "html"),
  "HorstmannCS-2024": ("Core Java 卷 I", "java"),
}

DIGITS = re.compile(r"^[\divxlcdmIVXLCDM]+$")
SECT = re.compile(r"^(\d+(?:\.\d+)+)\s+([A-Z][^.]{2,58})$")
HEADNUM = re.compile(r"^(.*?)\s+\d{1,3}\s+(\S.*)$")
CAPS = re.compile(r"^((?:[A-Z]{2,}[\s,&]+)+)(\S.*)$")
SMALLCAPS = re.compile(r"[a-z][A-Z][a-z]")


def esc(s):
  s = "".join(c for c in s if c >= " " or c == "\t")
  s = s.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
  s = s.replace("…", "...").replace("　", " ")
  s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
  return s.replace("$", "\\$")


def key(line):
  return re.sub(r"[^A-Za-z\u4e00-\u9fff]+", " ", line).strip().lower()


class Book:
  def __init__(self, path):
    self.reader = PdfReader(str(path))
    self.cache = {}

  def lines(self, page):
    if page not in self.cache:
      try:
        text = self.reader.pages[page - 1].extract_text() or ""
      except Exception:
        text = ""
      self.cache[page] = [s.strip() for s in text.splitlines() if s.strip()]
    return self.cache[page]

  def heads(self, pages):
    freq = {}
    for p in pages:
      ls = self.lines(p)
      if ls:
        k = key(ls[0])
        freq[k] = freq.get(k, 0) + 1
    return {k for k, v in freq.items() if v >= 3}

  def body(self, page, heads):
    out = []
    for line in self.lines(page):
      if SMALLCAPS.search(line) and len(line) < 45:
        continue
      m = HEADNUM.match(line)
      if m and len(m.group(1).split()) <= 5 and m.group(1)[:1].isupper():
        line = m.group(2)
      m = CAPS.match(line)
      if m:
        line = m.group(2)
      if key(line) in heads or DIGITS.match(line):
        continue
      out.append(line)
    return out

  def snippet(self, page, heads, words=14, limit=74):
    ls = self.body(page, heads)
    rich = [l for l in ls if sum(1 for t in l.split() if re.search(r"[A-Za-z]", t)) >= 4]
    out, n = [], 0
    for line in rich or ls:
      out.append(line)
      n += len(line.split())
      if n >= words:
        break
    s = re.sub(r"\s+", " ", " ".join(out)).strip(" \"“”'‘’")
    s = re.sub(r"(\w)- (\w)", r"\1\2", s)
    s = re.sub(r'"{2,}', '"', s)
    if len(s) > limit:
      s = s[:limit].rsplit(" ", 1)[0].rstrip(",;:.") + "..."
    return esc(s)

  def sections(self, a, b, heads):
    out = []
    for p in range(a, b + 1):
      for line in self.body(p, heads):
        m = SECT.match(line)
        if m:
          s = f"{m.group(1)} {m.group(2).strip()}"
          if s not in out:
            out.append(s)
    return out[:5]


def split_seg(name, short, a, b, size, strength=None, recall=None):
  out, p = [], a
  while p <= b:
    q = min(p + size - 1, b)
    out.append(dict(name=name, short=short, a=p, b=q, strength=strength, recall=recall))
    p = q + 1
  if len(out) > 1 and out[-1]["b"] - out[-1]["a"] + 1 < min(5, size):
    out[-2]["b"] = out[-1]["b"]
    out.pop()
  return out


def plan_daily(segments, size, strength=None):
  """按段表摊平页序, 每 size 页一张卡; 跨章时卡名写 A → B.

  页序里有洞 (前言, 空页) 时只走表里列出的页, 洞不补.
  """
  pages = []
  for name, short, a, b in segments:
    pages += [(p, name, short) for p in range(a, b + 1)]
  out, i = [], 0
  while i < len(pages):
    j = min(i + size, len(pages)) - 1
    p0, n0, s0 = pages[i]
    p1, n1, _ = pages[j]
    out.append(dict(name=n0 if n0 == n1 else f"{n0} → {n1}", short=s0, a=p0, b=p1, strength=strength))
    i = j + 1
  if len(out) > 1 and out[-1]["b"] - out[-1]["a"] + 1 < min(5, size):
    out[-2]["b"] = out[-1]["b"]
    out.pop()
  return out


def page_text(c):
  return f"p.{c['a']}" if c["a"] == c["b"] else f"pp.{c['a']}–{c['b']}"


ROW = re.compile(r"^\d+–\d+$")


def parse_readme(path):
  books, cur, recall = {}, None, {}
  for line in open(path, encoding="utf-8"):
    s = line.strip()
    m = re.search(r"教材[:：]\s*`([^`]+)\.pdf`", s)
    if m:
      cur = m.group(1)
      books[cur] = []
      continue
    if not s.startswith("|") or cur is None:
      continue
    cells = [c.strip() for c in s.strip("|").split("|")]
    if len(cells) < 3 or not ROW.match(cells[1]):
      continue
    a, b = (int(x) for x in cells[1].split("–"))
    if cells[2] in ("●", "○"):
      books[cur].append((cells[0], cells[0].split()[0], a, b, cells[2]))
      if len(cells) > 3:
        recall[(cur, cells[0])] = cells[3]
  return books, recall


def emit(rows, slot, cards, book, recall):
  bk = Book(PDF[book])
  pages = sorted({p for c in cards for p in (c["a"], c["b"] + 1) if p <= len(bk.reader.pages)})
  heads = bk.heads(pages)
  for i, c in enumerate(cards):
    start = bk.snippet(c["a"], heads)
    stop = bk.snippet(c["b"] + 1, heads) if c["b"] + 1 <= len(bk.reader.pages) else ""
    if len(stop.split()) < 4:
      stop = ""
    front = [f"**{book_title(book)}** · {page_text(c)}" + (f" · {c['strength']}" if c.get('strength') else ""),
             c["name"],
             f'起 p.{c["a"]} "{start}"',
             f'止 p.{c["b"] + 1} "{stop}" 之前' if stop else f"止 读完 p.{c['b']}"]
    back = [f"{page_text(c)} · {c['name']}" + (f" · {c['strength']}" if c.get("strength") else "")]
    if book == "ed4dse":
      back.append(f"第 {i + 1} 天 / 共 {len(cards)} 天")
    secs = bk.sections(c["a"], c["b"], heads)
    if secs:
      back.append("本段小节: " + ", ".join(esc(s) for s in secs))
    r = recall.get((book, c["name"]))
    if r:
      back.append("读完能认出: " + esc(r))
    back.append("读完点 Good, 没读完点 Again")
    rows.append(["\n\n".join(front), "\n\n".join(back), f"read::{book_key(book)}",
                 f"读书::{book_key(book)}"])


def book_key(book):
  return BOOKS[book][1] if book in BOOKS else book


def book_title(book):
  if book in BOOKS:
    return BOOKS[book][0]
  return {"ed4dse": "ED4DSE", "ching": "Ching 建筑"}[book]


def chapters():
  books, recall = {}, {}
  for folder in ("cpp", "py", "r", "latex", "lean", "git", "html", "java"):
    b, r = parse_readme(TUT / folder / "README.md")
    books.update(b)
    recall.update(r)
  return books, recall


def plan(book, books):
  size = DAILY[book]
  cards = []
  for name, short, a, b, st in books[book]:
    cards += split_seg(name, short, a, b, size, st)
  cards.sort(key=lambda c: c["a"])
  return cards


def main():
  books, recall = chapters()
  queue = {
    "精读": [("ed4dse", plan_daily(ED4DSE, DAILY["ed4dse"], "精")),
             ("ching", plan_daily(CHING, DAILY["ching"], "精"))],
    "通读": [(b, plan(b, books)) for b in (
      "HorstmannCS-2024", "RobbinsJN-2025", "LippmanSB-2013", "WickhamH-2023",
      "ChaconS-2014", "MatthesE-2023", "EijkhoutV-2007", "AvigadJ-2026", "BerryK-2026")],
  }
  rows = []
  for slot, items in queue.items():
    for book, cards in items:
      emit(rows, slot, cards, book, recall)
      print(f"{slot} {book:16s} {len(cards):3d} 段, 每天 {DAILY[book]} 页, 约 {len(cards)} 天")

  with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write("正面\t背面\t标签\t牌组名\n")
    for r in rows:
      f.write("\t".join(x.replace("\\", "\\\\").replace("\n", "\\n") for x in r) + "\n")
  per = {}
  for r in rows:
    per[r[3]] = per.get(r[3], 0) + 1
  for k, v in per.items():
    print(f"{v:4d}  {k}")
  print(f"TOTAL {len(rows)}  -> {OUT}")


if __name__ == "__main__":
  main()