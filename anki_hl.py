# -*- coding: utf-8 -*-
"""把卡面源码 (markdown + 行内 LaTeX) 渲染成带语法着色的内联 HTML.

Anki 编辑器不认 markdown, 只有把颜色写进字段才看得见; 复习页由 mdmath 模板
(textContent -> marked -> KaTeX) 重新渲染, 内联颜色在那一步自然剥掉, 不冲突.
配色取 GitHub 浅色系: 标题 #0550ae, 正文 #202020, 加粗 #1f2328,
反斜杠 #0550ae, 命令名 #8250df, 数字 #098658, 行内代码 #0a3069.
"""
from __future__ import annotations

import html
import re
import sys

HEAD = "#0550ae"
TEXT = "#202020"
BOLD = "#1f2328"
SLASH = "#0550ae"
NAME = "#8250df"
NUM = "#098658"
CODE = "#0a3069"
SYMBOL = "#cf222e"

# 关系符与希腊字母整段标红, 其余命令名标紫 (对齐参考卡的观感)
RED = set("""
to in notin subset supset subseteq supseteq ge le geq leq ne neq approx equiv
to in mapsto times cdot cdots dots ldots left right mid rvert lvert rVert lVert
cong sim simeq Rightarrow Leftarrow Leftrightarrow iff forall exists infty
alpha beta gamma Gamma delta Delta epsilon varepsilon zeta eta theta Theta
iota kappa lambda Lambda mu nu xi pi Pi rho sigma Sigma tau upsilon phi varphi
Phi chi psi Psi omega Omega blcksquare blacksquare qed
""".split())

TAG = re.compile(r"<[^>]+>")
SPAN = re.compile(r'<span style="([^"]*)">(.*?)</span>', re.S)
HEADING = re.compile(r"^#{1,6}\s")
MACRO = re.compile(r"[A-Za-z]+")
NUMBER = re.compile(r"\d+(?:\.\d+)?")

MATH_PAIRS = (("$$", "$$"), ("$", "$"))


def span(text: str, color: str, bold: bool = False) -> str:
  if not text:
    return ""
  weight = ";font-weight: bold;" if bold else ";"
  return f'<span style="color: {color}{weight}">{text}</span>'


def esc(text: str) -> str:
  return html.escape(text, quote=False)


def math(chunk: str, base: tuple[str, bool]) -> str:
  """数学段内部: 反斜杠蓝, 命令名紫 (关系符与希腊字母红), 数字绿, 其余裸写."""
  out, i = [], 0
  while i < len(chunk):
    ch = chunk[i]
    if ch == "\\":
      m = MACRO.match(chunk, i + 1)
      if m and m.group(0) in RED:
        out.append(span("\\" + m.group(0), SYMBOL))
        i = m.end()
        continue
      out.append(span("\\", SLASH))
      if m:
        out.append(span(m.group(0), NAME))
        i = m.end()
        continue
      i += 1
      continue
    if ch.isdigit():
      m = NUMBER.match(chunk, i)
      out.append(span(m.group(0), NUM))
      i = m.end()
      continue
    out.append(esc(ch))
    i += 1
  return "".join(out)


def line(text: str) -> str:
  base = (HEAD, True) if HEADING.match(text) else (TEXT, False)
  out, buf, i = [], [], 0

  def flush() -> None:
    if buf:
      out.append(span(esc("".join(buf)), *base))
      buf.clear()

  while i < len(text):
    rest = text[i:]
    if rest.startswith("**"):
      j = text.find("**", i + 2)
      if j > i:
        flush()
        out.append(span(esc(text[i:j + 2]), BOLD, True))
        i = j + 2
        continue
    if rest.startswith("$$") or rest.startswith("$"):
      mark = "$$" if rest.startswith("$$") else "$"
      j = text.find(mark, i + len(mark))
      if j > i:
        buf.append(mark)
        flush()
        out.append(math(text[i + len(mark):j], base))
        buf.append(mark)
        i = j + len(mark)
        continue
    if rest.startswith("`"):
      j = text.find("`", i + 1)
      if j > i:
        flush()
        out.append(span(esc(text[i:j + 1]), CODE))
        i = j + 1
        continue
    buf.append(text[i])
    i += 1
  flush()
  return "".join(out)


def render(text: str) -> str:
  """源码 -> `<div>` 行结构; 换行按 `<div>` 切, 行间补 `<br>`."""
  text = re.sub(r"<br\s*/?>", "\n", text)
  rows = [line(s) for s in text.split("\n")]
  body = "<br>".join(f"<div>{r}</div>" if r else "<div></div>" for r in rows)
  return f"<div>{body}</div>"


def unhtml(field: str) -> str:
  """字段 HTML -> 源码; 供批量重写时取回原文 (幂等)."""
  s = re.sub(r"<br\s*/?>", "\n", field)
  s = re.sub(r"</div>", "\n", s)
  s = re.sub(r"<div[^>]*>", "", s)
  s = SPAN.sub(lambda m: m.group(2), s)
  s = TAG.sub("", s)
  s = html.unescape(s)
  return s.rstrip("\n")


def main() -> None:
  if len(sys.argv) < 2:
    print(__doc__)
    return
  for path in sys.argv[1:]:
    src = open(path, encoding="utf-8").read()
    print(render(src))


if __name__ == "__main__":
  main()