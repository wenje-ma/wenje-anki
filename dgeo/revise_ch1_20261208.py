# -*- coding: utf-8 -*-
"""第 1 章卡面修订: 公式去空格 + 题卡按小问编号 + 去掉缩略语."""
import sqlite3, re, os, sys, io, time, shutil
from collections import Counter
sys.path.insert(0, r"D:\Documents\wenje-codes")
from md.math_space_strip.convert_span import convert_span
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
BAK = COL.replace("collection.anki2", "collection.anki2.bak-ch1-20261208")

# 题卡新背面: nid -> 文本
NEW_BACK = {}

NEW_BACK[1796611504030] = (
 "(1) 记 $f(t)=\\lvert a(t)\\rvert^2=\\lang{}a,a\\rang$. 由内积的双线性, $f'(t)=2\\lang{}a,a'\\rang$, "
 "故 $f$ 为常数等价于 $\\lang{}a,a'\\rang=0$; 反过来, $\\lang{}a,a'\\rang$ 恒为零说明 $f'$ 恒为零, $f$ 只能取常值.<br><br>"
 "(2) 方向不变指 $a=\\lvert a\\rvert{}e$, 其中 $e$ 是不变的单位向量. 此时 $a'=\\lvert a\\rvert'e+\\lvert a\\rvert{}e'=\\lvert a\\rvert'e$, "
 "与 $a$ 平行, 故 $a\\wedge{}a'=0$.<br><br>"
 "反过来, 设 $a\\wedge{}a'=0$, 则 $a'$ 与 $a$ 平行, 写成 $a'=\\lambda{}a$. 取 $u=a/\\lvert a\\rvert$, 由 $\\lvert u\\rvert=1$ 得 $\\lang{}u,u'\\rang=0$, "
 "而 $u'$ 又平行于 $a$, 即平行于 $u$, 故 $u'=0$, 方向不变.<br><br>"
 "两问同一套路: 把几何条件翻成导数条件, 再用导数恒为零即得常向量, 这就是命题 1.5.1."
)

NEW_BACK[1796611504057] = (
 "(1) 记 $J=\\int_a^b\\lvert\\alpha'\\rvert{}dt$. 先证 $L\\le{}J$: 对任一划分 $P$, 由微积分基本定理与积分的三角不等式, "
 "$\\lvert\\alpha(t_i)-\\alpha(t_{i-1})\\rvert\\le\\int_{t_{i-1}}^{t_i}\\lvert\\alpha'\\rvert{}dt$, 求和得 $L(\\alpha,P)\\le{}J$, 再对 $P$ 取上确界.<br><br>"
 "再证 $L\\ge{}J$: 由 $\\lvert x+y\\rvert\\ge\\lvert x\\rvert-\\lvert y\\rvert$, 每段有 "
 "$\\lvert\\alpha(t_i)-\\alpha(t_{i-1})\\rvert\\ge\\lvert\\alpha'(t_{i-1})\\rvert(t_i-t_{i-1})-\\varepsilon(t_i-t_{i-1})$, "
 "求和后令划分步长趋于零, 左端成为 Riemann 和, 故 $L(\\alpha,[a,b])\\ge{}J-\\varepsilon(b-a)$, 由 $\\varepsilon$ 任意即得.<br><br>"
 "(2) 设 $\\alpha$ 连接 $P,Q$, 取 $u=\\frac{Q-P}{\\lvert Q-P\\rvert}$, 则 $\\lvert\\alpha'\\rvert\\ge\\lang\\alpha',u\\rang=(\\lang\\alpha,u\\rang)'$, "
 "由 (1) 得 $L(\\alpha)\\ge\\lang Q-P,u\\rang=\\lvert Q-P\\rvert$, 右端正是直线段的长度.<br><br>"
 "等号成立当且仅当 $\\alpha'$ 处处与 $u$ 同向, 即 $\\alpha$ 就是直线段."
)

NEW_BACK[1796611504064] = (
 "依据命题 1.5.10, $\\kappa=\\frac{\\lvert r'\\wedge{}r''\\rvert}{\\lvert r'\\rvert^3}$, $\\tau=\\frac{(r',r'',r''')}{\\lvert r'\\wedge{}r''\\rvert^2}$, "
 "计算量都在叉积上, 用 $\\lvert u\\wedge{}v\\rvert^2=\\lvert u\\rvert^2\\lvert v\\rvert^2-\\lang{}u,v\\rang^2$ 比硬展开省事.<br><br>"
 "(1) $r'=(a\\sinh t,a\\cosh t,b)$, $r''=(a\\cosh t,a\\sinh t,0)$, $r'''=(a\\sinh t,a\\cosh t,0)$, 于是 "
 "$\\lvert r'\\rvert^2=a^2\\cosh2t+b^2$, $\\lvert r'\\wedge{}r''\\rvert^2=a^2(a^2+b^2\\cosh2t)$, $(r',r'',r''')=a^2b$, "
 "得 $\\kappa=\\frac{a\\sqrt{a^2+b^2\\cosh2t}}{(a^2\\cosh2t+b^2)^{3/2}}$, $\\tau=\\frac{b}{a^2+b^2\\cosh2t}$.<br><br>"
 "两者都随 $t$ 变, 故不是螺线.<br><br>"
 "(3) $r'=(-a\\cos t,a\\sin t,b)$, 由三角平方和得 $\\lvert r'\\rvert^2=a^2+b^2$ 为常数; 同法算得 "
 "$\\lvert r'\\wedge{}r''\\rvert^2=a^2(a^2+b^2)$, $(r',r'',r''')=-a^2b$, 故 $\\kappa=\\frac{a}{a^2+b^2}$, $\\tau=-\\frac{b}{a^2+b^2}$.<br><br>"
 "两者都是常数, 属命题 1.7.3 的圆柱螺线型; 挠率的符号随所取定向而变."
)

NEW_BACK[1796611504069] = (
 "(1) 平移使球心为原点, $\\lvert r\\rvert=R$. 由 $\\lvert t\\rvert=1$ 求导得 $\\lang r,t\\rang=0$; 再求导, 代入 $\\dot t=\\kappa{}n$ 得 "
 "$1+\\kappa\\lang r,n\\rang=0$, 即 $\\frac1\\kappa=\\lvert\\lang r,n\\rang\\rvert\\le\\lvert r\\rvert\\lvert n\\rvert=R$, 故 $\\kappa\\ge\\frac1R$.<br><br>"
 "(2) 记 $C=(\\frac1\\kappa)^2+(\\frac1\\tau(\\frac1\\kappa)')^2$, 题设 $C$ 为常数. 若 $(\\frac1\\kappa)'\\equiv0$, 则 $\\kappa$ 为常数, 结论成立.<br><br>"
 "若不然, 仿球面曲线判定的构造取 $\\tilde r=r+\\frac1\\kappa{}n+\\frac1\\tau(\\frac1\\kappa)'b$, 求导后只剩 $b$ 方向的分量 "
 "$\\frac\\tau\\kappa+\\frac{d}{ds}(\\frac1\\tau(\\frac1\\kappa)')$, 而 $C$ 为常数求导恰好把它消掉, 故 $\\tilde r$ 为常向量, "
 "且 $\\lvert r-\\tilde r\\rvert^2=C$, 曲线落在以 $\\tilde r$ 为心, 半径 $\\sqrt C$ 的球面上."
)

NEW_BACK[1796611504082] = (
 "(1) 平移使定点为原点, 每点的切线过原点即 $r=\\lambda{}t$. 对 $s$ 求导, 代入 Frenet 方程得 $t=\\lambda't+\\lambda\\kappa{}n$, "
 "比较系数得 $\\lambda'=1$, $\\lambda\\kappa=0$. 由 $\\lambda'=1$ 知 $\\lambda$ 不恒为零, 故 $\\kappa\\equiv0$, 由命题 1.5.1 是直线.<br><br>"
 "(2) 每点的主法线过原点即 $r=\\mu{}n$. 求导得 $t=\\mu'n+\\mu(-\\kappa{}t+\\tau{}b)$, 比较 $t,n,b$ 的系数得 "
 "$1=-\\mu\\kappa$, $\\mu'=0$, $\\mu\\tau=0$. 故 $\\mu$ 是非零常数, $\\kappa=-\\frac1\\mu$ 为常数, $\\tau\\equiv0$; "
 "由命题 1.6.3 是平面曲线, 由命题 1.7.3 知是半径 $\\frac1\\kappa=\\lvert\\mu\\rvert$ 的圆."
)


def fix_math(s):
    out, i = [], 0
    for m in re.finditer(r"\$([^$]+)\$", s):
        out.append(s[i:m.start()])
        out.append("$" + convert_span(m.group(1), Counter()) + "$")
        i = m.end()
    out.append(s[i:])
    return "".join(out).replace("&nbsp;", " ")


def plain(s):
    t = re.sub(r"<br\s*/?>", " ", s)
    t = re.sub(r"\$[^$]*\$", " ", t)
    t = re.sub(r"\*\*", "", t)
    return re.sub(r"\s+", " ", t).strip()[:100]


def main():
    apply = "--apply" in sys.argv
    if apply:
        shutil.copy2(COL, BAK)
    con = sqlite3.connect(COL)
    cols = con.execute("select n.id, n.tags, n.flds from notes n join cards c on c.nid=n.id where 1 order by c.due").fetchall()
    sel = [(nid, tg, f) for nid, tg, f in cols
           if " dgeo::1 " in " " + tg + " " or " dgq::hw1 " in " " + tg + " "]
    print("ch1 notes:", len(sel), "| apply:", apply)
    changed = 0
    for nid, tg, flds in sel:
        parts = flds.split("\x1f")
        front, back = fix_math(parts[0]), fix_math(parts[1])
        if nid in NEW_BACK:
            back = fix_math(NEW_BACK[nid])
        if parts[0] == front and parts[1] == back:
            continue
        changed += 1
        print("update nid", nid, "| back len", len(parts[1]), "->", len(back))
        if apply:
            newflds = "\x1f".join([front, back])
            con.execute("update notes set flds=?, mod=?, usn=-1, sfld=? where id=?",
                        (newflds, int(time.time() * 1000), plain(front), nid))
    if apply:
        con.commit()
        con.close()
    print("changed:", changed)


main()