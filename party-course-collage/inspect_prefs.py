# -*- coding: utf-8 -*-
import os, sqlite3, tempfile, shutil, glob
prefs = os.path.expandvars(r"%APPDATA%\Anki2\账户 1\prefs21.db")
if not os.path.exists(prefs):
    prefs = glob.glob(os.path.expandvars(r"%APPDATA%\Anki2\prefs21.db"))[0]
dst = os.path.join(tempfile.gettempdir(), "prefs.db")
shutil.copy2(prefs, dst)
c = sqlite3.connect(dst)
print(c.execute("select name from sqlite_master where type='table'").fetchall())
for t, in c.execute("select name from sqlite_master where type='table'"):
    try:
        print(t, c.execute(f"select * from {t} limit 3").fetchall())
    except Exception as e:
        print(e)
c.close()
