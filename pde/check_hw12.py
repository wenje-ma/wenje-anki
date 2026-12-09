# -*- coding: utf-8 -*-
# 只读核对 (连同 -wal / -shm 一起复制, 否则看不到未 checkpoint 的写入).
import sys, os, shutil, tempfile, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

BASE = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
tmpdir = os.path.join(tempfile.gettempdir(), "pde_ro")
os.makedirs(tmpdir, exist_ok=True)
for suf in ("", "-wal", "-shm"):
    src = BASE + suf
    dst = os.path.join(tmpdir, "collection.anki2" + suf)
    if os.path.exists(src):
        shutil.copyfile(src, dst)
        print("copied", suf or ".anki2", os.path.getsize(dst))
    else:
        print("missing", suf or ".anki2")

col = Collection(os.path.join(tmpdir, "collection.anki2"))
did = col.decks.id("偏微分方程")
rows = col.db.all("""
select c.due, n.tags, n.flds from cards c join notes n on n.id = c.nid
where c.did = ? and c.queue = 0 order by c.due
""", did)
print("new cards:", len(rows))
print("---- positions ----")
for due, tags, flds in rows:
    f = flds.split("\x1f")[0]
    head = re.sub("<br>", " / ", f)[:34]
    print(due, tags, "|", head)

print("---- lint pdeq ----")
BAN = [r"\left", r"\right", r"\big", r"\dfrac", r"\qquad", r"\langle", r"\vert", r"\overline", r"\boldsymbol"]
bad = 0
for due, tags, flds in rows:
    if "pdeq" not in (tags or ""):
        continue
    f, b = flds.split("\x1f")[:2]
    for name, txt in (("F", f), ("B", b)):
        for pat in BAN:
            if pat in txt:
                print("BAN", due, name, pat); bad += 1
        if txt.count("$") % 2:
            print("ODD$", due, name); bad += 1
        # 裸 < > (不在 &lt; &gt; 之内)
        stripped = txt.replace("&lt;", "@").replace("&gt;", "@").replace("<br>", "@")
        if "<" in stripped or ">" in stripped:
            print("RAWANGLE", due, name); bad += 1
        if "\\\\" in txt:
            print("DBLBACKSLASH", due, name); bad += 1
        if "、\u3001" in txt or "\u3001" in txt:
            print("DUNHAO", due, name); bad += 1
print("bad:", bad)
sys.stdout.flush()
os._exit(0)