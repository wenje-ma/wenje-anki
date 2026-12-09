# -*- coding: utf-8 -*-
"""微分几何卡组: 小问编号 (1)(2) -> "- " 无序列表 (2026-12-09 用户定).

用法: python bullets.py [--apply]
不带 --apply 只报告: 将改多少张, 剩余未被处理的 (n) 上下文.
库是唯一真相: 直接改 notes.flds, 同时置 mod / usn=-1 / sfld, 不走 col.update_note.
"""
import sqlite3, re, io, sys, os, time

sys.stdout.reconfigure(encoding="utf-8")
COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
TSV = r"D:\Documents\wenje-anki\dgeo\cards.tsv"

HEAD = re.compile(r"(?P<sep>^|<br>)(?P<sp>[ \t]*)\((?P<n>\d{1,2})\)[ \t]+")

# 交叉引用: 编号去掉后指不回去, 按内容改写. 键为 (nid, "F"/"B")
FIX = {
    (1796611504057, "B"): [
        ("由 (1) 得 $L(\\alpha)\\ge", "由上一小问的弧长公式得 $L(\\alpha)\\ge"),
    ],
    (1796611504180, "B"): [
        ("这是圆柱面展开后的度量, 与 (1) 一样平坦.", "这是圆柱面展开后的度量, 与平面极坐标的度量一样平坦."),
    ],
    (1796611504218, "B"): [
        ("由 (1) 在 $u=0$ 处取值", "由上面的曲率公式在 $u=0$ 处取值"),
    ],
    (1796611504240, "B"): [
        ("严格说: 由 (3) 每点局部对应一个球心", "严格说: 上面已得每点局部对应一个球心"),
    ],
    (1796611504242, "B"): [
        ("且由 (1) 严格大于零", "且由前面找到的椭圆点知它严格大于零"),
    ],
    (1796611504244, "B"): [
        ("代入 (2) 并注意", "代入 Codazzi 的两式并注意"),
        ("再把 (2) 的两式沿各自方向求一次导", "再把 Codazzi 的两式沿各自方向求一次导"),
    ],
    (1796611504260, "F"): [
        ("利用 (1) 和 Gauss-Bonnet 公式", "利用上面求得的 $k_g=1$ 和 Gauss-Bonnet 公式"),
    ],
    (1796611504269, "F"): [
        ("试利用 (2) 中局部 Gauss-Bonnet 公式", "试利用局部 Gauss-Bonnet 公式"),
    ],
    (1796736848366, "B"): [
        ("由 (1) 的判据", "由上面的判据"),
    ],
    (1796611504193, "F"): [
        ("都不等距:<br><br>(1) $S^{2}(1)$; (2) 圆柱面 $C$; (3) $z=x^{2}-y^{2}$.",
         "都不等距:<br><br>- $S^{2}(1)$;<br><br>- 圆柱面 $C$;<br><br>- $z=x^{2}-y^{2}$."),
    ],
    (1796611504203, "F"): [
        ("\\end{bmatrix}$, (1) 证明: ", "\\end{bmatrix}$,<br><br>- 证明: "),
        ("; (2) $\\tau_g=\\lambda_3$ 称为", ";<br><br>- $\\tau_g=\\lambda_3$ 称为"),
    ],
    (1796736848356, "B"): [
        ("由公理 (3) 得", "由与度量相容那条公理得"),
    ],
    (1796736848359, "B"): [
        ("由公理 (3) 得", "由与度量相容那条公理得"),
    ],
    (1796736848381, "B"): [
        ("要求: (1) 每片 $\\Sigma_\\alpha$ 是正则曲面片, 即一一参数化且 $r_u\\wedge{}r_v\\ne0$; "
         "(2) 任意 $\\Sigma_\\alpha\\cap\\Sigma_\\beta$ 仍是曲面片, 且拼接映射 "
         "$r_\\beta^{-1}\\circ{}r_\\alpha$ 可微. ",
         "要求:<br><br>"
         "- 每片 $\\Sigma_\\alpha$ 是正则曲面片, 即一一参数化且 $r_u\\wedge{}r_v\\ne0$;<br><br>"
         "- 任意 $\\Sigma_\\alpha\\cap\\Sigma_\\beta$ 仍是曲面片, 且拼接映射 "
         "$r_\\beta^{-1}\\circ{}r_\\alpha$ 可微.<br><br>"),
    ],
    (1796736848383, "B"): [
        ("使 (1) 覆盖 $\\Sigma$; (2) $\\Sigma_\\alpha\\cap\\Sigma_\\beta\\ne\\emptyset$ 时 "
         "$n_\\alpha=n_\\beta$.",
         "使<br><br>- 诸片覆盖 $\\Sigma$;<br><br>- $\\Sigma_\\alpha\\cap\\Sigma_\\beta\\ne\\emptyset$ 时 "
         "$n_\\alpha=n_\\beta$.<br><br>"),
        ("条件 (2) 无法满足", "上述第二条无法满足"),
    ],
    (1796736848389, "B"): [
        ("剖分要求: (1) 每点在某个三角形上, 内部点属唯一三角形; "
         "(2) 边上的非顶点恰属两个三角形, 且该点在两者内部的并中; "
         "(3) 顶点处只有有限个三角形, 任两三角形至多有一条公共边.",
         "剖分要求:<br><br>"
         "- 每点在某个三角形上, 内部点属唯一三角形;<br><br>"
         "- 边上的非顶点恰属两个三角形, 且该点在两者内部的并中;<br><br>"
         "- 顶点处只有有限个三角形, 任两三角形至多有一条公共边."),
    ],
    (1796736848353, "B"): [
        ("(2) 四条公理: (1) 对第一个变元 $C^\\infty$ 线性; (2) 对第二个变元满足 Leibniz 法则; "
         "(3) 与度量相容, 即 $W\\lang{}V_1,V_2\\rang=\\lang{}D_WV_1,V_2\\rang+\\lang{}V_1,D_WV_2\\rang$; "
         "(4) 无挠, 即 $D_{r_\\alpha}r_\\beta=D_{r_\\beta}r_\\alpha$. "
         "(1)(2) 只保证 $D$ 由系数 $C^\\varepsilon{}_{\\alpha\\beta}$ 决定, 真正把系数锁死成 $\\Gamma$ 的是 (3)(4).",
         "四条公理:<br><br>"
         "- 对第一个变元 $C^\\infty$ 线性;<br><br>"
         "- 对第二个变元满足 Leibniz 法则;<br><br>"
         "- 与度量相容, 即 $W\\lang{}V_1,V_2\\rang=\\lang{}D_WV_1,V_2\\rang+\\lang{}V_1,D_WV_2\\rang$;<br><br>"
         "- 无挠, 即 $D_{r_\\alpha}r_\\beta=D_{r_\\beta}r_\\alpha$.<br><br>"
         "前两条只保证 $D$ 由系数 $C^\\varepsilon{}_{\\alpha\\beta}$ 决定, 真正把系数锁死成 $\\Gamma$ 的是后两条."),
        ("锁死三步: (1)(2) 把 $D$ 化归到 $C^\\varepsilon{}_{\\alpha\\beta}$; "
         "(3) 给 $\\partial_\\alpha{}g_{\\varepsilon\\tau}="
         "C^\\mu{}_{\\alpha\\varepsilon}g_{\\mu\\tau}+C^\\mu{}_{\\alpha\\tau}g_{\\mu\\varepsilon}$; "
         "(4) 给 $C$ 的对称性;",
         "锁死分三步: 前两条公理把 $D$ 化归到 $C^\\varepsilon{}_{\\alpha\\beta}$; "
         "第三条公理给 $\\partial_\\alpha{}g_{\\varepsilon\\tau}="
         "C^\\mu{}_{\\alpha\\varepsilon}g_{\\mu\\tau}+C^\\mu{}_{\\alpha\\tau}g_{\\mu\\varepsilon}$; "
         "第四条公理给 $C$ 的对称性;"),
    ],
}

MATH = re.compile(r"\$[^$]*\$")
ENUM = re.compile(r"\((\d{1,2})\)")


def plain(s):
    t = re.sub(r"<br\s*/?>", " ", s)
    t = re.sub(r"\$[^$]*\$", " ", t)
    t = re.sub(r"\*\*", "", t)
    return re.sub(r"\s+", " ", t).strip()[:100]


def convert(s, nid, side, log):
    for old, new in FIX.get((nid, side), []):
        if old not in s:
            log.append("!! 找不到待替换串 %s %s: %s" % (nid, side, old[:40]))
            continue
        s = s.replace(old, new)
    s = HEAD.sub(lambda m: m.group("sep") + m.group("sp") + "- ", s)
    while "<br><br> " in s or " <br><br>" in s:
        s = s.replace("<br><br> ", "<br><br>").replace(" <br><br>", "<br><br>")
    return s


def leftovers(s):
    """去掉 $...$ 后仍残留的 (n)"""
    return ENUM.findall(MATH.sub("", s))


def main():
    apply = "--apply" in sys.argv
    con = sqlite3.connect(COL)
    con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    did = con.execute("select id from decks where name=?", (DECK,)).fetchone()[0]
    rows = con.execute("""select n.id, n.flds from notes n
        where n.id in (select nid from cards where did=?) order by n.id""", (did,)).fetchall()
    log, upd, left, marks = [], [], [], 0
    for nid, flds in rows:
        f, b = flds.split("\x1f")
        nf = convert(f, nid, "F", log)
        nb = convert(b, nid, "B", log)
        marks += len(HEAD.findall(f)) + len(HEAD.findall(b))
        if nf != f or nb != b:
            upd.append((nid, nf, nb))
        for side, s in (("F", nf), ("B", nb)):
            for m in leftovers(s):
                i = s.find("(" + m + ")")
                left.append((nid, side, s[max(0, i - 30):i + 12]))
    print("notes:", len(rows), "待改:", len(upd), "转换的编号标记:", marks)
    print("残留 (n) 不在 $...$ 内的:", len(left))
    for x in left:
        print("   ", x[0], x[1], "|", x[2])
    for l in log:
        print(l)
    show = [a for a in sys.argv[1:] if a.isdigit()]
    for nid, flds in rows:
        if str(nid) in show:
            f, b = flds.split("\x1f")
            print("=" * 20, nid)
            print("F:", convert(f, nid, "F", []))
            print("B:", convert(b, nid, "B", []))
    if apply:
        now = int(time.time() * 1000)
        for nid, nf, nb in upd:
            con.execute("update notes set flds=?, mod=?, usn=-1, sfld=? where id=?",
                        (nf + "\x1f" + nb, now, plain(nf), nid))
        con.commit()
        print("written:", len(upd))
        rows = con.execute("""select n.id, n.tags, n.flds, c.due, c.type, c.queue from notes n
            join cards c on c.nid = n.id where c.did=? order by c.due, c.type, c.queue""",
                           (did,)).fetchall()
        with open(TSV, "w", encoding="utf-8", newline="\n") as fh:
            for nid, tags, flds, due, t, q in rows:
                f, b = flds.split("\x1f")
                fh.write("\t".join([" ".join(sorted(tags.split())), "%d/%d" % (t, q),
                                    f.replace("\n", " "), b.replace("\n", " ")]) + "\n")
        print("cards.tsv 回写:", len(rows))
    sys.stdout.flush()


if __name__ == "__main__":
    main()