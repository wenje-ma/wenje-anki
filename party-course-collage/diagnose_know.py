# -*- coding: utf-8 -*-
import os, shutil, sqlite3, tempfile, time, glob

APP = os.path.expandvars(r"%APPDATA%\Anki2\账户 1")
COL = os.path.join(APP, "collection.anki2")
BACKUPS = [
    ("current", COL),
    ("midterm-bak", os.path.join(APP, "collection.anki2.bak-midterm-20261209")),
    ("resuspend-b", os.path.join(APP, "collection.anki2.bak-resuspend-20261209b")),
    ("resuspend", os.path.join(APP, "collection.anki2.bak-resuspend-20261209")),
]

TMP = os.path.join(tempfile.gettempdir(), "anki_know_diag")
os.makedirs(TMP, exist_ok=True)


def copy_db(src, name):
    dst = os.path.join(TMP, name + ".anki2")
    shutil.copy2(src, dst)
    for ext in ("-wal", "-shm"):
        p = src + ext
        if os.path.exists(p):
            shutil.copy2(p, dst + ext)
    c = sqlite3.connect(dst)
    c.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    return c


def summarize(label, c):
    print("\n==", label, "==")
    q_note = "select count(*) from notes where tags like '%know%'"
    print("know notes:", c.execute(q_note).fetchone()[0])
    rows = c.execute(
        """select d.name, c.queue, count(*) from cards c
           join notes n on n.id=c.nid
           join decks d on d.id=c.did
           where n.tags like '%know%'
           group by d.name, c.queue order by d.name, c.queue"""
    ).fetchall()
    for r in rows:
        print("deck/queue:", r)
    print("queue all know:", c.execute(
        """select c.queue, count(*) from cards c join notes n on n.id=c.nid
           where n.tags like '%know%' group by c.queue"""
    ).fetchall())
    start = time.mktime(time.strptime("2026-12-09", "%Y-%m-%d"))
    cids = [r[0] for r in c.execute(
        "select c.id from cards c join notes n on n.id=c.nid where n.tags like '%know%'")]
    if cids:
        ph = ",".join("?" * len(cids))
        print("revlog today know:", c.execute(
            f"select count(*) from revlog where cid in ({ph}) and id>=?", [*cids, start*1000]).fetchone()[0])
    return set(r[0] for r in c.execute(
        "select c.id from cards c join notes n on n.id=c.nid where n.tags like '%know%'"))

sets = {}
for i, (label, src) in enumerate(BACKUPS):
    if not os.path.exists(src):
        print("missing", label, src)
        continue
    c = copy_db(src, str(i))
    sets[label] = summarize(label, c)
    c.close()

if "current" in sets and "midterm-bak" in sets:
    print("\ncurrent missing vs midterm-bak:", len(sets["midterm-bak"] - sets["current"]))
    print("current extra vs midterm-bak:", len(sets["current"] - sets["midterm-bak"]))
