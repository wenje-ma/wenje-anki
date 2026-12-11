# -*- coding: utf-8 -*-
"""把被误重排的 47 张暂停题卡的 due 还原成备份里的值.

第一版 build_kp34.py 把 is:new 全取进来重排, 暂停的题卡也被写了 due.
这里从备份读回原值, 只改 due 并把 usn 置 -1.
"""
import os
import shutil
import sqlite3
import sys
import tempfile

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
BAK = COL + ".bak-kp34-20261211"
APPLY = "--apply" in sys.argv or os.environ.get("RESTORE_APPLY") == "1"

d = tempfile.mkdtemp()
cur = os.path.join(d, "cur.anki2")
shutil.copy2(COL, cur)
for suf in ("-wal", "-shm"):
  if os.path.exists(COL + suf):
    shutil.copy2(COL + suf, cur + suf)
bak = os.path.join(d, "bak.anki2")
shutil.copy2(BAK, bak)

con = sqlite3.connect(cur)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
b = sqlite3.connect(bak)
b.create_collation("unicase", lambda a, b2: (a.lower() > b2.lower()) - (a.lower() < b2.lower()))

old = dict(b.execute("select id, due from cards").fetchall())
rows = con.execute("select id, due from cards where queue=-1").fetchall()
diff = [(cid, due, old.get(cid)) for cid, due in rows if old.get(cid) != due]
print("暂停卡", len(rows), "其中 due 被改动的", len(diff))
for cid, due, o in diff[:5]:
  print("  ", cid, due, "->", o)

if APPLY and diff:
  for cid, due, o in diff:
    con.execute("update cards set due=?, usn=-1 where id=?", (o, cid))
  con.execute("update col set mod=?", (int(__import__("time").time() * 1000),))
  con.commit()
  print("已还原", len(diff), "张")

chk = con.execute("select count(*) from cards where queue=-1 and usn=-1").fetchone()[0]
print("暂停且 usn=-1:", chk)
con.close()
b.close()
sys.stdout.flush()