import sys, os, time
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from anki.sync_pb2 import SyncAuth

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)
print("before: col.mod", col.db.scalar("select mod from col"), "ls", col.db.scalar("select ls from col"),
      "notes usn=-1", col.db.scalar("select count(*) from notes where usn=-1"))
auth = SyncAuth(hkey=r"LBc(>o-OudE:}xt`", endpoint="https://sync35.ankiweb.net/")
try:
    print("status:", col.sync_status(auth))
    out = col.sync_collection(auth, True)
    print("sync out:", out)
except Exception as e:
    print("ERR", type(e).__name__, e)
print("after: col.mod", col.db.scalar("select mod from col"), "ls", col.db.scalar("select ls from col"),
      "usn", col.db.scalar("select usn from col"),
      "notes usn=-1", col.db.scalar("select count(*) from notes where usn=-1"))
sys.stdout.flush()
col.close()
os._exit(0)