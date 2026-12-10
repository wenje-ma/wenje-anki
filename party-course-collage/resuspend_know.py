r"""把 2026-12-09 重置成新卡的那批原暂停卡重新挂起 (type=0, queue=-1, 不产生复习记录).

暂停名单的唯一来源: collection.anki2.bak-dgdash-20261209 里 queue=-1 的卡 (12-06 起挂起的那批, 共 66).
不要用 bak-yzyh2-20261209: 那份里 learning 卡 (基层组织五项重点任务) 已被重置成新卡, 只有 65 张.
跑法: 系统 Python, 工作目录不能在 D:\Anki (会劫持 python313.dll).
"""
import sqlite3, shutil, os, tempfile, time, sys

APP = os.path.expandvars(r"%APPDATA%\Anki2\账户 1")
COL = os.path.join(APP, "collection.anki2")
BAK = os.path.join(APP, "collection.anki2.bak-dgdash-20261209")
TMP = os.path.join(tempfile.gettempdir(), "ankisuspend")
os.makedirs(TMP, exist_ok=True)


def copy_db(path, name):
    dst = os.path.join(TMP, name)
    shutil.copy2(path, dst)
    for ext in ("-wal", "-shm"):
        p = path + ext
        if os.path.exists(p):
            shutil.copy2(p, dst + ext)
    c = sqlite3.connect(dst)
    c.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    return c


Q = ("select c.id, n.flds, n.tags, c.queue from cards c join notes n on n.id=c.nid "
     "where n.tags like '%清单%' or n.tags like '%党史%' or n.tags like '%关键词%' "
     "or n.tags like '%数字%' or n.tags like '%know%'")

old = copy_db(BAK, "old.anki2")
ids = [r[0] for r in old.execute(Q).fetchall() if r[3] == -1]
old.close()
print("suspended list:", len(ids))
if not ids:
    sys.exit("empty list, abort")

if "--apply" not in sys.argv:
    print("dry run, use --apply")
    sys.exit(0)

shutil.copy2(COL, COL + ".bak-resuspend-20261209b")
print("backup:", COL + ".bak-resuspend-20261209b")

db = sqlite3.connect(COL)
db.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
now = int(time.time() * 1000)
ph = ",".join("?" * len(ids))
before = db.execute(f"select count(*) from cards where id in ({ph}) and queue=-1", ids).fetchone()[0]
print("already suspended before:", before)
db.execute(
    f"update cards set type=0, queue=-1, due=0, ivl=0, factor=0, reps=0, lapses=0, left=0, "
    f"odue=0, odid=0, usn=-1, mod=? where id in ({ph})", [now] + ids)
db.execute("delete from revlog where cid in (%s)" % ph, ids)
db.execute("update col set mod=?", (now,))
db.commit()
after = db.execute(f"select count(*) from cards where id in ({ph}) and queue=-1", ids).fetchone()[0]
print("suspended after:", after)
decks = db.execute("select d.name, sum(c.queue=0), sum(c.queue=-1), count(*) from cards c "
                   "join decks d on d.id=c.did where d.name like '%应知应会%' group by d.name").fetchall()
print("deck review/new/suspend:", decks)
print("queue dist:", db.execute("select queue, count(*) from cards c join decks d on d.id=c.did "
                                "where d.name like '%应知应会%' group by queue").fetchall())
db.close()
print("done")
