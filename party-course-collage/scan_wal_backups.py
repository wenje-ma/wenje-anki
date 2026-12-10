# -*- coding: utf-8 -*-
import os, sqlite3, tempfile, shutil, time, glob, re

APP = os.path.expandvars(r"%APPDATA%\Anki2\账户 1")
TMP = os.path.join(tempfile.gettempdir(), "anki_wal_scan")
os.makedirs(TMP, exist_ok=True)

def load(main, tag):
    dst = os.path.join(TMP, tag + ".anki2")
    shutil.copy2(main, dst)
    base = os.path.basename(main)
    m = re.match(r"collection\.anki2\.(.*)", base)
    wal = None
    if m:
        cand = os.path.join(APP, "collection.anki2-wal.bak-" + m.group(1))
        if os.path.exists(cand):
            wal = cand
    if wal:
        shutil.copy2(wal, dst + "-wal")
    c = sqlite3.connect(dst)
    c.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    return c

def know(c):
    cols = [x[1] for x in c.execute("pragma table_info(notes)")]
    if "tags" not in cols:
        return "0=1"
    return "n.tags like '%know%' or n.tags like '%清单%' or n.tags like '%党史%' or n.tags like '%关键词%' or n.tags like '%数字%'"

for main in sorted(glob.glob(os.path.join(APP, "collection.anki2.bak-*")), key=os.path.getmtime, reverse=True):
    if main.endswith(("-wal", "-shm")):
        continue
    try:
        tag = re.sub(r"[^A-Za-z0-9]+", "_", os.path.basename(main))
        c = load(main, tag)
        w = know(c)
        notes = c.execute(f"select count(*) from notes where {w}").fetchone()[0]
        queues = dict(c.execute(f"select c.queue, count(*) from cards c join notes n on n.id=c.nid where {w} group by c.queue").fetchall())
        rev = c.execute(f"select count(*), max(r.id) from revlog r join cards c on c.id=r.cid join notes n on n.id=c.nid where {w}").fetchone()
        last = time.strftime("%H:%M:%S", time.localtime(rev[1]/1000)) if rev[1] else "-"
        print(time.strftime("%m-%d %H:%M", time.localtime(os.path.getmtime(main))), os.path.basename(main), "notes", notes, "queues", queues, "rev", rev[0], "last", last)
        c.close()
    except Exception as e:
        print("ERR", os.path.basename(main), type(e).__name__, e)
