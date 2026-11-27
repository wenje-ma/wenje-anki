import sys

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

PATH = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(PATH)
print("VERSION", getattr(anki, "__version__", "?"))
print("MODELS", [m for m in dir(col.models) if not m.startswith("_")])
print("DECKS", [m for m in dir(col.decks) if not m.startswith("_")])
print("DECKNAMES", [d.name for d in col.decks.all()])
nt = col.models.by_name("Basic")
print("NOTETYPE", [m for m in dir(nt) if not m.startswith("_")] if nt else None)
print("TEMPLATE_KEYS", list(nt["tmpls"][0].keys()) if nt else None)
print("SCHED", [m for m in dir(col.sched) if "deck_due" in m or "count" in m])
col.close()
print("CLOSED")
