# -*- coding: utf-8 -*-
import os, zipfile, glob, sqlite3, tempfile, shutil, time

APP = os.path.expandvars(r"%APPDATA%\Anki2\账户 1")
BACK = os.path.join(APP, "backups")
TMP = os.path.join(tempfile.gettempdir(), "anki_pkg_scan")
os.makedirs(TMP, exist_ok=True)

def know_where(c):
    cols = [x[1] for x in c.execute("pragma table_info(notes)")]
    if "tags" in cols:
        return "n.tags like '%know%' or n.tags like '%清单%' or n.tags like '%党史%' or n.tags like '%关键词%' or n.tags like '%数字%'"
    tagids = [r[0] for r in c.execute("select tagid from tags where name like '%know%' or name like '%清单%' or name like '%党史%' or name like '%关键词%' or name like '%数字%'")]
    if not tagids:
        return "0=1"
    ph = ",".join("?" * len(tagids))
    return f"n.id in (select nid from notes_tags where tagid in ({ph}))"

def report(path, dst, tag):
    c = sqlite3.connect(dst)
    c.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    where = know_where(c)
    notes = c.execute(f"select count(*) from notes n where {where}").fetchone()[0]
    queues = c.execute(f"select c.queue, count(*) from cards c join notes n on n.id=c.nid where {where} group by c.queue").fetchall()
    rev = c.execute(f"select count(*), max(r.id) from revlog r join cards c on c.id=r.cid join notes n on n.id=c.nid where {where}").fetchone()
    c.close()
    last = time.strftime("%H:%M:%S", time.localtime(rev[1]/1000)) if rev[1] else "-"
    print(time.strftime("%m-%d %H:%M", time.localtime(os.path.getmtime(path))), os.path.basename(path), "notes", notes, "queues", dict(queues), "rev", rev[0], "last", last)

for p in sorted(glob.glob(os.path.join(BACK, "*.colpkg")), key=os.path.getmtime, reverse=True)[:8]:
    try:
        z = zipfile.ZipFile(p)
        names = [n for n in z.namelist() if n.endswith("collection.anki2")]
        dst = os.path.join(TMP, os.path.basename(p) + ".anki2")
        with z.open(names[0]) as src, open(dst, "wb") as out:
            shutil.copyfileobj(src, out)
        report(p, dst, "pkg")
    except Exception as e:
        print("ERR", os.path.basename(p), type(e).__name__, e)
