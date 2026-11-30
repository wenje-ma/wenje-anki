import sys

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

sys.stdout.reconfigure(encoding="utf-8")

COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COLL)
cids = col.find_cards('deck:"NGSL+NAWL" is:suspended')
col.sched.unsuspend_cards(cids)
print("UNSUSPENDED", len(cids))
print("ACTIVE_CARDS", len(col.find_cards('deck:"NGSL+NAWL"')))
col.close()
