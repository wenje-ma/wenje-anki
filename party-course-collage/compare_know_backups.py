# -*- coding: utf-8 -*-
import os, glob, sqlite3, tempfile, shutil, time

APP = os.path.expandvars(r"%APPDATA%\Anki2\账户 1")
TMP = os.path.join(tempfile.gettempdir(), "anki_know_backups")
os.makedirs(TMP, exist_ok=True)

paths = []
paths.extend(glob.glob(os.path.join(APP, "collection.anki2.bak-*")))
paths.extend(glob.glob(os.path.join(APP, "backup-*", "collection.anki2")))
paths = [p for p in paths if not p.endswith("-wal") and not p.endswith("-shm")]


def open_copy(src, tag):
    dst = os.path.join(TMP, tag + ".anki2")
    shutil.copy2(src, dst)
    for ext in ("-wal", "-shm"):
        p = src + ext
        if os.path.exists(p):
            shutil.copy2(p, dst + ext)
    # wal backup naming may be collection.anki2-wal.bak-X; attach by copied dst-wal if source wal exists
    c = sqlite3.connect(dst)
    c.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    return c


def snapshot(c):
    q = """select c.id, c.queue, c.due, c.ivl, c.reps, c.lapses
           from cards c join notes n on n.id=c.nid
           where n.tags like '%know%' or n.tags like '%清单%' or n.tags like '%党史%'
             or n.tags like '%关键词%' or n.tags like '%数字%'"""
    cards = {r[0]: r[1:] for r in c.execute(q)}
    rev = c.execute(
        """select count(*), max(r.id) from revlog r
           join cards c on c.id=r.cid join notes n on n.id=c.nid
           where n.tags like '%know%' or n.tags like '%清单%' or n.tags like '%党史%'
             or n.tags like '%关键词%' or n.tags like '%数字%'""").fetchone()
    queues = {}
    for _, qq, _, _, _ in cards.values():
        queues[qq] = queues.get(qq, 0) + 1
    return cards, {"cards": len(cards), "queues": queues, "revlog": rev[0], "last_rev": rev[1]}

current = os.path.join(APP, "collection.anki2")
allp = [("current", current)] + [(os.path.basename(p), p) for p in sorted(paths, key=os.path.getmtime)]
base_cards = None
rows = []
for i, (label, src) in enumerate(allp):
    if not os.path.exists(src):
        continue
    try:
        c = open_copy(src, str(i))
        cards, stat = snapshot(c)
        if label == "current":
            base_cards = cards
        diff = ""
        if base_cards is not None and label != "current":
            changed = sum(1 for k in base_cards if k in cards and cards[k] != base_cards[k])
            missing = len(set(base_cards) - set(cards))
            diff = f"changed_vs_current={changed} missing={missing}"
        rows.append((os.path.getmtime(src), label, stat, diff))
        c.close()
    except Exception as e:
        print("ERR", label, type(e).__name__, e)

for mtime, label, stat, diff in sorted(rows, reverse=True):
    print(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(mtime)), label, stat, diff)
