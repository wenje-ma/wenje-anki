# -*- coding: utf-8 -*-
"""默认普通合并同步; 只有显式设置 ANKI_FORCE_UPLOAD=1 才强制本机覆盖 Web."""
import os
import shutil
import sys
import time

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from anki.sync_pb2 import SyncAuth

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"


def stats(db, label):
    print(label,
          "mod", db.scalar("select mod from col"),
          "ls", db.scalar("select ls from col"),
          "usn", db.scalar("select usn from col"),
          "cards usn=-1", db.scalar("select count(*) from cards where usn=-1"),
          "notes usn=-1", db.scalar("select count(*) from notes where usn=-1"),
          "suspended", db.scalar("select count(*) from cards where queue=-1"))


def backup_collection():
    stamp = time.strftime("%Y%m%d-%H%M%S")
    dst = COL + ".bak-pre-force-" + stamp
    shutil.copy2(COL, dst)
    print("force upload backup:", dst)


col = Collection(COL)
stats(col.db, "before:")
auth = SyncAuth(hkey=r"LBc(>o-OudE:}xt`", endpoint="https://sync35.ankiweb.net/")
try:
    print("status:", col.sync_status(auth))
    if os.environ.get("ANKI_FORCE_UPLOAD") == "1":
        backup_collection()
        out = col.full_upload_or_download(auth=auth, server_usn=None, upload=True)
        print("force upload out:", out)
    else:
        out = col.sync_collection(auth, True)
        print("normal sync out:", out)
except Exception as e:
    print("ERR", type(e).__name__, e)
stats(col.db, "after:")
sys.stdout.flush()
col.close()
os._exit(0)
