# -*- coding: utf-8 -*-
import os, glob, sqlite3, zipfile, tempfile, shutil, time

APP = os.path.expandvars(r"%APPDATA%\Anki2\账户 1")
BACK = os.path.join(APP, "backups")
TMP = os.path.join(tempfile.gettempdir(), "anki_backup_scan")
os.makedirs(TMP, exist_ok=True)

def query_db(path, tag):
    dst = os.path.join(TMP, tag + ".anki2")
    shutil.copy2(path, dst)
    for ext in ("-wal", "-shm"):
        p = path + ext
        if os.path.exists(p):
            shutil.copy2(p, dst + ext)
    c = sqlite3.connect(dst)
    c.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    where = """n.tags like '%know%' or n.tags like '%清单%' or n.tags like '%党史%'
             or n.tags like '%关键词%' or n.tags like '%数字%'"""
    notes = c.execute(f"select count(*) from notes where {where}").fetchone()[0]
    queues = c.execute(f"select c.queue, count(*) from cards c join notes n on n.id=c.nid where {where} group by c.queue").fetchall()
    rev = c.execute(f"""select count(*), max(r.id) from revlog r join cards c on c.id=r.cid
                        join notes n on n.id=c.nid where {where}""").fetchone()
    c.close()
    return notes, dict(queues), rev[0], rev[1]

items = []
for p in glob.glob(os.path.join(BACK, "*.colpkg")):
    items.append((p, "colpkg"))
for p in glob.glob(os.path.join(APP, "collection.anki2.bak-*")):
    if not p.endswith(("-wal", "-shm")):
        items.append((p, "anki2"))

for i, (p, kind) in enumerate(sorted(items, key=lambda x: os.path.getmtime(x[0]), reverse=True)):
    try:
        if kind == "colpkg":
            z = zipfile.ZipFile(p)
            names = [n for n in z.namelist() if n.endswith("collection.anki2")]
            if not names:
                continue
            dst = os.path.join(TMP, f"pkg{i}.anki2")
            with z.open(names[0]) as src, open(dst, "wb") as out:
                shutil.copyfileobj(src, out)
            notes, queues, rev, last = query_db(dst, f"pkg{i}")
        else:
            notes, queues, rev, last = query_db(p, f"bak{i}")
        last_s = time.strftime("%H:%M:%S", time.localtime(last/1000)) if last else "-"
        print(time.strftime("%m-%d %H:%M", time.localtime(os.path.getmtime(p))), os.path.basename(p),
              "notes", notes, "queues", queues, "rev", rev, "last", last_s)
    except Exception as e:
        print("ERR", os.path.basename(p), type(e).__name__, e)
