"""暂停三组习题卡: 泛函 faq::hw*, 微分几何 dgq::*, 偏微分 pdeq::*。

只改 cards.queue (走 sched.suspend_cards, usn 自动置 -1), 不动 due 与复习记录。
不带 --apply 只报告。
"""
import sys, os, shutil, datetime

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
PREFIXES = ("faq::hw", "dgq::", "pdeq::")
APPLY = "--apply" in sys.argv or os.environ.get("SUSPEND_APPLY") == "1"

# 备份
if APPLY:
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    bak = COL + ".bak-suspendq-" + stamp
    for suf in ("", "-wal", "-shm"):
        if os.path.exists(COL + suf):
            shutil.copy2(COL + suf, bak + suf)
    print("backup:", bak)

col = Collection(COL)

targets = []   # (deck, nid, tag)
for nid in col.db.list("select id from notes"):
    note = col.get_note(nid)
    tags = note.tags
    for p in PREFIXES:
        if any(t.startswith(p) for t in tags):
            targets.append((note, p))
            break

print("符合 tag 的笔记:", len(targets))
by_prefix = {}
for note, p in targets:
    by_prefix.setdefault(p, [0, 0])
    for c in note.cards():
        by_prefix[p][0] += 1
        if c.queue == -1:
            by_prefix[p][1] += 1
for p in PREFIXES:
    tot, sus = by_prefix.get(p, [0, 0])
    print(f"  {p:<10} 卡 {tot} 张, 已暂停 {sus}, 待停 {tot - sus}")

cids = [c.id for note, _ in targets for c in note.cards() if c.queue != -1]
print("待停合计:", len(cids))

if APPLY and cids:
    col.sched.suspend_cards(cids)
    print("已暂停:", len(cids))

# 复查
after = {p: [0, 0] for p in PREFIXES}
for nid in col.db.list("select id from notes"):
    note = col.get_note(nid)
    for p in PREFIXES:
        if any(t.startswith(p) for t in note.tags):
            for c in note.cards():
                after[p][0] += 1
                if c.queue == -1:
                    after[p][1] += 1
            break
print("复查（总卡 / 暂停）:")
for p in PREFIXES:
    print(f"  {p:<10} {after[p][0]} / {after[p][1]}")

for did, name in col.db.all("select id, name from decks"):
    if name in ("泛函分析", "微分几何", "偏微分方程"):
        tot = col.db.scalar("select count(*) from cards where did=?", did)
        sus = col.db.scalar("select count(*) from cards where did=? and queue=-1", did)
        newc = col.db.scalar("select count(*) from cards where did=? and queue=0", did)
        print(f"牌组 {name}: 卡 {tot}, 暂停 {sus}, 新卡 {newc}")

col.close()
sys.stdout.flush()
os._exit(0)