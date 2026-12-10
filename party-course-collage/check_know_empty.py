# -*- coding: utf-8 -*-
import os, sqlite3, tempfile, shutil
APP = os.path.expandvars(r"%APPDATA%\Anki2\账户 1")
COL = os.path.join(APP, "collection.anki2")
dst = os.path.join(tempfile.gettempdir(), "know_empty.anki2")
shutil.copy2(COL, dst)
for ext in ("-wal", "-shm"):
    p = COL + ext
    if os.path.exists(p):
        shutil.copy2(p, dst + ext)
c = sqlite3.connect(dst)
c.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
print("blank know notes:", c.execute(
    "select count(*) from notes where tags like '%know%' and (flds='' or flds is null)").fetchone()[0])
print("tags:")
for r in c.execute("select tags, count(*) from notes where tags like '%know%' group by tags order by 2 desc"):
    print(r)
c.close()
