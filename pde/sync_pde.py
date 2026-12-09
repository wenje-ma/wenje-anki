import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from anki.sync_pb2 import SyncAuth

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)
auth = SyncAuth(hkey=r"LBc(>o-OudE:}xt`", endpoint="https://sync35.ankiweb.net/")
try:
    st = col.sync_status(auth)
    print("status:", st)
    out = col.sync_collection(auth, True)
    print("sync out:", out)
except Exception as e:
    print("ERR", type(e).__name__, e)
sys.stdout.flush()
os._exit(0)