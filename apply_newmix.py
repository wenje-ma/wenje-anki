import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
LOG = r"D:\Documents\wenje-anki\newmix_apply.log"
f = open(LOG, "w", encoding="utf-8")
def p(*a):
    print(*a, file=f)

AFTER = 1  # REVIEW_MIX_AFTER_REVIEWS

try:
    col = Collection(COL)
    p("== before ==")
    for c in col.decks.all_config():
        p("  ", c.get("id"), repr(c.get("name")), "newMix=", c.get("newMix"), "perDay=", c.get("newPerDay"), "revPerDay=", c.get("revPerDay"))
    p("col.mod/ls:", col.db.scalar("select mod from col"), col.db.scalar("select ls from col"))

    changed = []
    for c in col.decks.all_config():
        if c.get("newMix") != AFTER:
            c["newMix"] = AFTER
            col.decks.update_config(c)
            changed.append((c.get("id"), c.get("name")))
    p("changed:", changed)

    p("== after ==")
    for c in col.decks.all_config():
        p("  ", c.get("id"), repr(c.get("name")), "newMix=", c.get("newMix"))
    p("== decks -> config ==")
    for d in col.decks.all():
        cf = col.decks.config_dict_for_deck_id(d["id"])
        p("   deck", d["id"], repr(d["name"]), "-> conf", cf.get("id"), repr(cf.get("name")), "newMix=", cf.get("newMix"))
    p("col.mod/ls after:", col.db.scalar("select mod from col"), col.db.scalar("select ls from col"))
    p("deck_config usn rows:", list(col.db.list("select id,name,usn from deck_config")))
    col.close()
except Exception as e:
    import traceback
    p("ERR", type(e).__name__, e)
    p(traceback.format_exc())
f.flush(); f.close()
sys.stdout.flush()
os._exit(0)
