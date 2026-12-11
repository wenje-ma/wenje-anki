import sys, os, time
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from anki.sync_pb2 import SyncAuth

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
LOG = r"D:\Documents\wenje-anki\newmix_sync.log"
f = open(LOG, "w", encoding="utf-8")
def p(*a):
    print(*a, file=f)

col = None
try:
    col = Collection(COL)
    p("pre  mod/ls/usn:", col.db.scalar("select mod from col"), col.db.scalar("select ls from col"), col.db.scalar("select usn from col"))
    p("pre  deck_config usn:", list(col.db.all("select id,usn from deck_config")))
    auth = SyncAuth(hkey=r"LBc(>o-OudE:}xt`", endpoint="https://sync35.ankiweb.net/")
    p("status:", col.sync_status(auth))
    out = col.sync_collection(auth, True)
    p("sync out:", out)
    p("post status:", col.sync_status(auth))
    p("post mod/ls/usn:", col.db.scalar("select mod from col"), col.db.scalar("select ls from col"), col.db.scalar("select usn from col"))
    p("post deck_config usn:", list(col.db.all("select id,usn from deck_config")))
    p("post newMix:", [(c.get("name"), c.get("newMix")) for c in col.decks.all_config()])
except Exception as e:
    import traceback
    p("ERR", type(e).__name__, e)
    p(traceback.format_exc())
try:
    if col is not None:
        col.close()
except Exception:
    pass
f.flush(); f.close()
sys.stdout.flush()
os._exit(0)
