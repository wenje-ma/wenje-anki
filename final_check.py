# -*- coding: utf-8 -*-
r"""安装前终检: 命令粘连, 实体, 裸尖括号, 笔记数."""
import sqlite3, re, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
P = r"D:\Documents\wenje-anki\_built.anki2"
B = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2.bak-mdcode-20261209"
S = r"C:\Users\wenje\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.sessions\38459344989814018\agents\m_0cwGaXL0Okt\recover\state_current.anki2"


def open_db(p):
    c = sqlite3.connect(p)
    c.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    return dict(c.execute("select id, flds from notes").fetchall())


new, old, base = open_db(P), open_db(B), open_db(S)
print("notes:", len(new), "备份:", len(old), "state_current:", len(base))
print("nid 集合一致:", set(new) == set(base))
s = "\x1f".join(new.values())
checks = {
    "命令粘连 \\lang字母": r"\\(?:lang|rang|lvert|rvert|kappa|omega|lambda|wedge|quad)[a-zA-Z]",
    "&amp; 双转义": r"&amp;(?:lt|gt);",
    "字段裸 <": r"<(?![a-zA-Z/])",
    '字段 =""': r'=""',
    "连续两个 br 之外的 <br>": r"(?<!<br>)<br>(?!<br>)",
    "\\left/\\right 残留": r"\\left|\\right",
    "$$ 内嵌 <br>": r"\$\$[^$]*<br>",
}
for name, rx in checks.items():
    hits = re.findall(rx, s)
    print("  %-22s %3d" % (name, len(hits)), hits[:5])
# 18 张新建卡的文字是否被动过
extra = [n for n in new if n not in old]
print("新增笔记:", len(extra), "其中文字与 state_current 相同:",
      sum(1 for n in extra if re.sub(r"\$[^$]*\$", "", new[n]) == re.sub(r"\$[^$]*\$", "", base[n])))
sys.stdout.flush()
