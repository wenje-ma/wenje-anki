# -*- coding: utf-8 -*-
import os, sqlite3, tempfile, shutil, time

APP = os.path.expandvars(r"%APPDATA%\Anki2\账户 1")
COL = os.path.join(APP, "collection.anki2")
TMP = os.path.join(tempfile.gettempdir(), "anki_know_diag")
os.makedirs(TMP, exist_ok=True)
dst = os.path.join(TMP, "current2.anki2")
shutil.copy2(COL, dst)
for ext in ("-wal", "-shm"):
    p = COL + ext
    if os.path.exists(p):
        shutil.copy2(p, dst + ext)
c = sqlite3.connect(dst)
c.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))

print("decks:")
for r in c.execute("select id, name from decks order by name"):
    print(r)

print("\nall cards by deck/queue:")
for r in c.execute(
    """select d.name, c.queue, count(*) from cards c join decks d on d.id=c.did
       group by d.name, c.queue order by d.name, c.queue"""):
    print(r)

start = time.mktime(time.strptime("2026-12-09", "%Y-%m-%d")) * 1000
print("\nrevlog today all:", c.execute("select count(*) from revlog where id>=?", [start]).fetchone()[0])
print("revlog today by deck:")
for r in c.execute(
    """select d.name, count(*) from revlog r join cards c on c.id=r.cid
       join decks d on d.id=c.did where r.id>=? group by d.name order by 2 desc""", [start]):
    print(r)

print("\nknow recent revlog:")
for r in c.execute(
    """select c.id, n.tags, r.id, r.ease, r.type, r.ivl, c.due
       from revlog r join cards c on c.id=r.cid join notes n on n.id=c.nid
       where n.tags like '%know%' order by r.id desc limit 20"""):
    print(r)

print("\nknow due by queue:")
today = int(time.time() // 86400)
for r in c.execute(
    """select c.queue, count(*), sum(c.due<=?), min(c.due), max(c.due)
       from cards c join notes n on n.id=c.nid
       where n.tags like '%know%' group by c.queue""", [today]):
    print(r)
c.close()
