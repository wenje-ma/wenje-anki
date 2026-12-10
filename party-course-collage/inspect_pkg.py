# -*- coding: utf-8 -*-
import os, zipfile, sqlite3, tempfile, shutil, glob
p = sorted(glob.glob(os.path.join(os.path.expandvars(r"%APPDATA%\Anki2\账户 1\backups"), "*.colpkg")), key=os.path.getmtime)[-1]
z = zipfile.ZipFile(p)
print(z.namelist())
for name in [n for n in z.namelist() if n.startswith("collection.anki2")]:
    dst = os.path.join(tempfile.gettempdir(), "inspect_" + name.replace(".", "_") + ".anki2")
    with z.open(name) as s, open(dst, "wb") as o:
        shutil.copyfileobj(s, o)
    try:
        c = sqlite3.connect(dst)
        print(name, "notes", c.execute("select count(*) from notes").fetchone()[0], "cards", c.execute("select count(*) from cards").fetchone()[0],
              "know", c.execute("select count(*) from notes where tags like '%know%' or tags like '%清单%' or tags like '%党史%' or tags like '%关键词%' or tags like '%数字%'").fetchone()[0])
        c.close()
    except Exception as e:
        print(name, "ERR", type(e).__name__, e)
