# -*- coding: utf-8 -*-
"""把 2026 期末新增考点 (多项式拓扑 / 最大模原理) 的知识点卡追加进 拓扑 牌组.

一条考点一组例卡, 正面是具体任务, 背面解答里带出定理名, 与 topo::1..4 同一体例.
标签 topo::5, 排在讲义四讲那批之后. 重复执行按正面文本去重, 不会灌两遍.
"""
import sys

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki"]
import anki

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "拓扑"
NOTETYPE = "mdmath"
TAG = "topo::5"

CARDS = [
    # 代数基本定理: 局部下降, 线性项非零
    (
        "取 $p\\left(z\\right)=z^3+2z+5$. 说明 $z=0$ 不是 $\\left|p\\right|$ 的最小值点: 给出一个方向与一阶估计, 使 $\\left|p\\right|$ 沿它立即变小.",
        "沿负实轴取 $w=-t$ ($t&gt;0$), 则 $p\\left(-t\\right)=5-2t-t^3$, 在 $0&lt;t&lt;1$ 上 $\\left|p\\left(-t\\right)\\right|=5-2t-t^3&lt;5$."
        "<br><br>一般情形: 设 $p\\left(z_0+w\\right)=p\\left(z_0\\right)+c_kw^k+\\cdots$ ($c_k$ 为首个非零系数), 取 $w=t\\zeta$ 使 $c_k\\zeta^k/p\\left(z_0\\right)$ 落在负实轴上, 则 "
        "$\\left|p\\left(z_0+w\\right)\\right|^2=\\left|p\\left(z_0\\right)\\right|^2\\left(1-2\\lambda{}t^k+O\\left(t^{k+1}\\right)\\right)&lt;\\left|p\\left(z_0\\right)\\right|^2$."
        "<br><br>这一步是 **代数基本定理** 证明里的局部下降: $p\\left(z_0\\right)\\ne0$ 处的模总能压小.",
    ),
    # 代数基本定理: 局部下降, 一阶项为零
    (
        "$p\\left(z\\right)=z^2+2z+2$ 在 $z=-1$ 处满足 $p\\left(-1\\right)=1\\ne0$ 而 $p'\\left(-1\\right)=0$. 写出 $p$ 在 $-1$ 处的展开, 并仍说明 $\\left|p\\right|$ 在 $-1$ 附近能变小.",
        "令 $w=z+1$, 则 $p=1+w^2$: 一阶项为零, 首个非零项是 $w^2$. 取 $w=it$ ($0&lt;t&lt;\\sqrt2$), 得 $\\left|p\\right|=\\left|1-t^2\\right|&lt;1$."
        "<br><br>一般地要看首个非零的 $c_kw^k$ 而不是 $c_1w$: $\\zeta$ 取成使 $c_k\\zeta^k/p\\left(z_0\\right)$ 为负实数即可, $k$ 的奇偶不影响结论."
        "<br><br>故只要 $p\\left(z_0\\right)\\ne0$, $z_0$ 的任何邻域内都有模更小的点. 这是 **代数基本定理** 的局部下降引理, 与 $p'\\left(z_0\\right)$ 是否为零无关.",
    ),
    # 紧性给出最小值点
    (
        "对 $p\\left(z\\right)=z^3-2z+2$, 估一个 $R$, 使 $\\left|z\\right|\\ge{}R$ 时 $\\left|p\\left(z\\right)\\right|\\ge\\left|p\\left(0\\right)\\right|$, 并说明 $\\left|p\\right|$ 的最小值点落在 $\\overline{D}\\left(0,R\\right)$ 内.",
        "$\\left|p\\left(z\\right)\\right|\\ge\\left|z\\right|^3-2\\left|z\\right|-2$. 取 $R=2$: 右端在 $\\left|z\\right|=2$ 处等于 $2=\\left|p\\left(0\\right)\\right|$, 而 $\\left|z\\right|&gt;2$ 时严格大于 $2$."
        "<br><br>$\\overline{D}\\left(0,2\\right)$ 紧, $\\left|p\\right|$ 连续, 由 **定理 3.7 (紧集上的极值)** 最小值在某个 $z_0\\in\\overline{D}\\left(0,2\\right)$ 处达到."
        "<br><br>盘外不小于 $\\left|p\\left(0\\right)\\right|$, 盘内的 $z_0$ 不大于 $\\left|p\\left(0\\right)\\right|$, 故 $z_0$ 就是 $\\mathbb{C}$ 上的最小值点.",
    ),
    # 代数基本定理: 骨架
    (
        "把紧性与局部下降两步接起来, 写出 **代数基本定理** 的证明骨架, 并对 $p\\left(z\\right)=z^2+1$ 指出最小值点.",
        "第一步: 由 $\\left|p\\left(z\\right)\\right|\\ge\\left|z\\right|^n-\\left|a_{n-1}\\right|\\left|z\\right|^{n-1}-\\cdots-\\left|a_0\\right|$ 得 $\\left|z\\right|\\to\\infty$ 时 $\\left|p\\left(z\\right)\\right|\\to\\infty$, 故最小值 $m$ 在某个紧圆盘上取到, 最小值点 $z_0$ 存在."
        "<br><br>第二步: 若 $p\\left(z_0\\right)\\ne0$, 局部下降给出 $\\left|p\\right|&lt;m$ 的点, 与 $m$ 的定义矛盾, 故 $p\\left(z_0\\right)=0$."
        "<br><br>对 $z^2+1=\\left(z-i\\right)\\left(z+i\\right)$: $m=0$, 最小值点 $z=\\pm{}i$, 两处都取到.",
    ),
    # 最大模原理: 边界取最大
    (
        "求 $\\left|z^2+1\\right|$ 在 $\\overline{D}\\left(0,2\\right)$ 上的最大值与取到点, 并说明为什么不必逐点查内部.",
        "边界 $\\left|z\\right|=2$ 上 $\\left|z^2+1\\right|\\le\\left|z\\right|^2+1=5$, 等号要求 $\\left|z\\right|=2$ 且 $z^2$ 与 $1$ 同向, 即 $z=\\pm2$, 两处都取到 $5$."
        "<br><br>内部 $z=0$ 只给 $1$. 由 **最大模原理** (多项式版), 非常数多项式的 $\\left|p\\right|$ 在闭圆盘上没有内部最大值, 最大值必在边界达到."
        "<br><br>故最大值为 $5$, 取到点 $z=\\pm2$.",
    ),
    # 最小模原理: 对偶
    (
        "$p\\left(z\\right)=z^3+3$ 在 $\\overline{D}\\left(0,1\\right)$ 上没有零点. 求 $\\left|p\\right|$ 的最小值点, 并说明为什么它也在边界上.",
        "$\\left|p\\left(z\\right)\\right|\\ge3-\\left|z\\right|^3\\ge2$, 等号要求 $\\left|z\\right|=1$ 且 $z^3=-1$, 即 $z=-1$; 内部严格大于 $2$."
        "<br><br>$p$ 在含闭圆盘的开集上无零点, $1/p$ 解析, 对它用 **最大模原理**: $\\left|1/p\\right|$ 的最大值在 $\\left|z\\right|=1$ 上, 即 $\\left|p\\right|$ 的最小值在边界. 这条对偶结论称 **最小模原理**.",
    ),
    # 最大模原理: 内点只能是鞍点
    (
        "$p\\left(z\\right)=z^3-3z$ 在 $\\overline{D}\\left(0,1\\right)$ 内的临界点是 $z=-1$. 说明 $-1$ 处 $\\left|p\\right|$ 只到鞍点而非局部极大, 并求 $\\left|p\\right|$ 在该圆盘上的最大模.",
        "$p\\left(-1\\right)=2$. 令 $w=z+1$, 则 $p=2-3w^2+w^3$, $\\left|p\\left(-1+w\\right)\\right|=2-3\\operatorname{Re}w^2+O\\left(\\left|w\\right|^3\\right)$."
        "<br><br>沿实数 $w$ 得 $2-3w^2&lt;2$, 沿 $w=it$ 得 $2+3t^2&gt;2$: 一降一升, 是鞍点, 故内点取不到最大模."
        "<br><br>边界 $\\left|z\\right|=1$ 上 $\\left|p\\left(z\\right)\\right|=\\left|z\\right|\\left|z^2-3\\right|=\\left|z^2-3\\right|$, 在 $z=\\pm{}i$ 处得 $4$. 由 **最大模原理**, 最大模为 $4$.",
    ),
]


def main():
  col = Collection(COLL)
  nt = col.models.by_name(NOTETYPE)
  if nt is None:
    col.close()
    sys.exit(f"缺笔记类型 {NOTETYPE}")
  did = col.decks.id_for_name(DECK)
  if did is None:
    col.close()
    sys.exit(f"缺牌组 {DECK}")

  have = {col.get_note(nid)["Front"] for nid in col.find_notes(f'deck:"{DECK}"')}
  added = 0
  for front, back in CARDS:
    if front in have:
      continue
    note = col.new_note(nt)
    note["Front"] = front
    note["Back"] = back
    note.tags = [TAG]
    col.add_note(note, did)
    added += 1
  print(f"ADDED {added}, SKIP {len(CARDS) - added}")
  n = len(col.find_cards('deck:"%s"' % DECK))
  print(f"总卡 {n} 张")
  col.close()


if __name__ == "__main__":
  main()