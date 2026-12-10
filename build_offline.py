# -*- coding: utf-8 -*-
r"""离线重建集合: 复原误伤字段 -> 全库按 MATH.md 换命令去空白 -> 校验 -> 落盘.

用法: python build_offline.py            (只构建到临时文件并校验)
      python build_offline.py --install  (校验通过后替换正式集合)
"""
import sqlite3, re, sys, os, shutil, tempfile, time, collections

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"D:\Documents\wenje-codes")
from md.math_space_strip.convert_span import convert_span

BASE = r"C:\Users\wenje\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.sessions\38459344989814018\agents\m_0cwGaXL0Okt\recover\state_current.anki2"
CLEAN = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2.bak-mdcode-20261209"
TARGET = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
OUT = r"D:\Documents\wenje-anki\_built.anki2"

BIG = re.compile(r"\\(?:bigg|Bigg|big|Big)[lrm]?[ \t]*(?=[()\[\]{}|/\\])")
RULES = [
    ("dfrac/tfrac", re.compile(r"\\[dt]frac(?![a-zA-Z])"), r"\\frac"),
    ("epsilon", re.compile(r"\\epsilon(?![a-zA-Z])"), r"\\varepsilon"),
    ("langle", re.compile(r"\\langle(?![a-zA-Z])"), r"\\lang"),
    ("rangle", re.compile(r"\\rangle(?![a-zA-Z])"), r"\\rang"),
    ("iff", re.compile(r"\\iff(?![a-zA-Z])"), r"\\leftrightarrow"),
    ("implies", re.compile(r"\\implies(?![a-zA-Z])"), r"\\rightarrow"),
    ("qquad", re.compile(r"\\qquad(?![a-zA-Z])"), r"\\quad"),
    ("left|", re.compile(r"\\left[ \t]*\|"), r"\\lvert"),
    ("right|", re.compile(r"\\right[ \t]*\|"), r"\\rvert"),
    ("overline", re.compile(r"\\overline(?![a-zA-Z])"), r"\\bar"),
    ("mathbf R", re.compile(r"\\mathbf[ \t]*\{?R\}?"), r"\\mathbb{R}"),
    ("mathbf 1", re.compile(r"\\mathbf[ \t]*\{?1\}?"), r"\\mathbb{1}"),
    ("lt/gt", re.compile(r"\\(lt|gt)(?![a-zA-Z])"), None),
    ("vert", re.compile(r"\\vert(?![a-zA-Z])"), r"\\rvert"),
    ("Vert", re.compile(r"\\Vert(?![a-zA-Z])"), r"\\rVert"),
]
HTML = re.compile(r"<br\s*/?>|&lt;|&gt;|&amp;")
# 预览端 mathfix 会按栈补 \left/\right, 源码里不写; 隐形定界符 \left./\right. 成对保留
LR = [
    (re.compile(r"\\left[ \t]*(?=[(\[\]])"), ""),
    (re.compile(r"\\left[ \t]*\\\{"), r"\\{"),
    (re.compile(r"\\right[ \t]*(?=[)\]])"), ""),
    (re.compile(r"\\right[ \t]*\\\}"), r"\\}"),
]
COUNTS = collections.Counter()


def plain(s):
    t = re.sub(r"<br\s*/?>", " ", s)
    t = re.sub(r"\$[^$]*\$", " ", t)
    t = re.sub(r"\*\*", "", t)
    return re.sub(r"\s+", " ", t).strip()[:100]


def rule(tex):
    for name, rx, rep in RULES:
        h = len(rx.findall(tex))
        if h:
            COUNTS[name] += h
            tex = rx.sub(lambda m: "&lt;" if m.group(1) == "lt" else "&gt;", tex) if rep is None else rx.sub(rep, tex)
    for rx, rep in LR:
        h = len(rx.findall(tex))
        if h:
            COUNTS["left/right"] += h
            tex = rx.sub(rep, tex)
    h = len(BIG.findall(tex))
    if h:
        COUNTS["big-family"] += h
        tex = BIG.sub("", tex)
    return tex


def strip_tex(tex):
    tex = rule(tex)
    keep = {}

    def mask(m):
        k = "\x00%d\x00" % len(keep)
        keep[k] = m.group(0)
        return k

    t = HTML.sub(mask, tex)
    t = convert_span(t, collections.Counter())
    for k, v in keep.items():
        t = t.replace(k, v)
    return t


def convert_field(s):
    out, i, n = [], 0, len(s)
    while i < n:
        if s.startswith("$$", i):
            j = s.find("$$", i + 2)
            if j < 0:
                out.append(s[i:]); break
            out.append("$$" + strip_tex(s[i + 2:j]) + "$$"); i = j + 2; continue
        if s[i] == "$":
            j = s.find("$", i + 1)
            if j < 0:
                out.append(s[i:]); break
            out.append("$" + strip_tex(s[i + 1:j]) + "$"); i = j + 1; continue
        k = s.find("$", i)
        if k < 0:
            out.append(s[i:]); break
        out.append(s[i:k]); i = k
    return "".join(out)


def tokenize(s):
    out, i, buf, n = [], 0, [], len(s)
    while i < n:
        m = re.match(r"\$\$.+?\$\$", s[i:], re.S) if s.startswith("$$", i) else None
        m2 = re.match(r"\$.+?\$", s[i:], re.S) if (not m and s[i] == "$") else None
        if m:
            if buf: out.append(("text", "".join(buf))); buf = []
            out.append(("math", m.group(0))); i += m.end(); continue
        if m2:
            if buf: out.append(("text", "".join(buf))); buf = []
            out.append(("math", m2.group(0))); i += m2.end(); continue
        buf.append(s[i]); i += 1
    if buf: out.append(("text", "".join(buf)))
    return out


def texts(flds):
    return [t for k, t in tokenize(flds) if k == "text"]


shutil.copy2(BASE, OUT)
if os.path.exists(OUT + "-wal"):
    os.remove(OUT + "-wal")
con = sqlite3.connect(OUT)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
bak = sqlite3.connect(CLEAN)
bak.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
old = dict(bak.execute("select id, flds from notes").fetchall())
rows = con.execute("select id, flds from notes").fetchall()
now = int(time.time() * 1000)
restored, changed = [], []
for nid, flds in rows:
    base = flds
    if "{}br" in flds:                     # 误伤: 换回备份里的干净文本
        if nid in old:
            base = old[nid]
            restored.append(nid)
        else:
            print("!! 备份里没有", nid)
    new = "\x1f".join(convert_field(p) for p in base.split("\x1f"))
    if new != flds:
        changed.append(nid)
        con.execute("update notes set flds=?, mod=?, usn=-1, sfld=? where id=?",
                    (new, now, plain(new.split("\x1f")[0]), nid))
con.execute("update col set mod=?", (now,))
con.commit()
con.execute("pragma wal_checkpoint(TRUNCATE)")
con.commit()
con.close()
print("复原字段:", len(restored), " 改写字段:", len(changed))
for k, v in COUNTS.most_common():
    print("  %-14s %4d" % (k, v))

# ---- 校验 ----
chk = sqlite3.connect(OUT)
chk.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
rows2 = dict(chk.execute("select id, flds from notes").fetchall())
bad_text, bad_shape, math_space = [], [], []
for nid in rows2:
    ref = old[nid] if nid in old else None
    if ref is None:
        continue
    a, b = rows2[nid], None
    ta, tb = texts(ref), texts(rows2[nid])
    # 参考文本须与改后文本一致(除 $$ 内含 <br> 的段落)
    if ta != tb:
        bad_text.append(nid)
    for k, t in tokenize(rows2[nid]):
        if k == "math":
            inner = t[1:-1] if not t.startswith("$$") else t[2:-2]
            if re.search(r"\s", inner):
                math_space.append((nid, t[:60]))
print("公式外文字与备份不一致:", len(bad_text), bad_text[:8])
print("公式内残留空白:", len(math_space), math_space[:6])
print("含 {}br:", sum(1 for f in rows2.values() if "{}br" in f))
unbal = []
for nid, f in rows2.items():
    for k, t in tokenize(f):
        if k != "math":
            continue
        inner = t[2:-2] if t.startswith("$$") else t[1:-1]
        op = len(re.findall(r"[(\[]", inner)) + len(re.findall(r"\\\{|\\lang(?![a-zA-Z])|\\lvert(?![a-zA-Z])|\\lVert(?![a-zA-Z])", inner))
        cl = len(re.findall(r"[)\]]", inner)) + len(re.findall(r"\\\}|\\rang(?![a-zA-Z])|\\rvert(?![a-zA-Z])|\\rVert(?![a-zA-Z])", inner))
        if op != cl:
            unbal.append((nid, op, cl, t[:50]))
print("定界符不配平的公式段:", len(unbal), unbal[:6])
for pat, name in [(r"\\[dt]frac(?![a-zA-Z])", "dfrac"), (r"\\(?:bigg|Bigg|big|Big)[lrm]?(?![a-zA-Z])", "big"),
                  (r"\\epsilon(?![a-zA-Z])", "epsilon"), (r"\\langle|\\rangle", "angle"),
                  (r"\\overline(?![a-zA-Z])", "overline"), (r"\\qquad(?![a-zA-Z])", "qquad"),
                  (r"\\(?:lt|gt)(?![a-zA-Z])", "ltgt"), (r"\\mathbf(?![a-zA-Z])", "mathbf")]:
    s = "\x1f".join(rows2.values())
    print("  残留 %-9s %d" % (name, len(re.findall(pat, s))))
chk.close()
if "--install" in sys.argv and not bad_text:
    shutil.copy2(OUT, TARGET)
    for e in ("-wal", "-shm"):
        p = TARGET + e
        if os.path.exists(p):
            os.remove(p)
    print("已替换正式集合")
sys.stdout.flush()
