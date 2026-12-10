# -*- coding: utf-8 -*-
import os, sqlite3, tempfile, shutil, glob
APP = os.path.expandvars(r"%APPDATA%\Anki2\账户 1")
for main in sorted(glob.glob(os.path.join(APP, "collection.anki2.bak-dgdash*"))):
    dst = os.path.join(tempfile.gettempdir(), "schema.anki2")
    shutil.copy2(main, dst)
    c = sqlite3.connect(dst)
    print(main, os.path.getsize(main))
    print([x[1] for x in c.execute("pragma table_info(notes)")])
    print(c.execute("select name from sqlite_master where type='table'").fetchall())
    c.close()
