# -*- coding: utf-8 -*-
r"""清掉微分几何牌组卡面里的细间距 \,

默认只报告, 带 --apply 才落库. 删 \, 时若它夹在控制词与字母之间
(\varphi\,dt, \oint\tau\,ds), 直接删会粘成未定义命令, 补空组写成 \varphi{}dt;
其余位置直删. 改完同时抬 notes.mod / col.mod, usn 置 -1, sfld 同步更新.
"""
import sqlite3
import sys
import time

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
TS = "\\,"
APPLY = "--apply" in sys.argv


def strip_thin_space(s):
    """返回 (新串, 直删处数, 补空组处数)."""
    out = []
    plain = guard = 0
    i = 0
    n = len(s)
    while i < n:
        if s.startswith(TS, i):
            j = i
            while j > 0 and s[j - 1].isalpha():
                j -= 1
            is_control_word = j > 0 and s[j - 1] == "\\"
            nxt = s[i + 2] if i + 2 < n else ""
            if is_control_word and nxt.isalpha():
                out.append("{}")
                guard += 1
            else:
                plain += 1
            i += 2
            continue
        out.append(s[i])
        i += 1
    return "".join(out), plain, guard


def glued(s):
    """控制词后面紧跟字母的处数 (未定义命令)."""
    hits = 0
    i = 0
    n = len(s)
    while i < n:
        if s[i] == "\\":
            j = i + 1
            while j < n and s[j].isalpha():
                j += 1
            if j < n and s[j].isalpha() and j > i + 1:
                hits += 1
            i = j
            continue
        i += 1
    return hits


def main():
    con = sqlite3.connect(COL)
    con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    did = con.execute("select id from decks where name=?", (DECK,)).fetchone()[0]
    rows = con.execute(
        """select n.id, n.flds, n.sfld from notes n
           where n.id in (select nid from cards where did=?) order by n.id""",
        (did,),
    ).fetchall()
    plain = guard = changed = 0
    plan = []
    for nid, flds, sfld in rows:
        new_fields = []
        hit = 0
        for f in flds.split("\x1f"):
            nf, p, g = strip_thin_space(f)
            new_fields.append(nf)
            hit += p + g
            plain += p
            guard += g
        if not hit:
            continue
        changed += 1
        new_sfld, _, _ = strip_thin_space(sfld)
        plan.append((nid, "\x1f".join(new_fields), new_sfld))

    print("牌组 %s: 笔记 %d 张, 待改 %d 张, 直删 %d 处, 补空组 %d 处"
          % (DECK, len(rows), changed, plain, guard))
    if not APPLY:
        print("dry-run, 未落库; 加 --apply 落地")
        con.close()
        return

    now = int(time.time() * 1000)
    for nid, flds, sfld in plan:
        con.execute("update notes set flds=?, sfld=?, mod=?, usn=-1 where id=?",
                    (flds, sfld, now, nid))
    con.execute("update col set mod=?", (now,))
    con.commit()

    # 回读核对
    left = 0
    bad = 0
    for nid, flds, sfld in plan:
        got = con.execute("select flds from notes where id=?", (nid,)).fetchone()[0]
        left += got.count(TS)
        bad += glued(got)
        if got != flds:
            print("回读不符", nid)
    print("落库后: 残留 %d 处, 控制词粘连 %d 处" % (left, bad))
    print("notes usn=-1: %d, col.mod %d" % (
        con.execute("select count(*) from notes where usn=-1").fetchone()[0],
        con.execute("select mod from col").fetchone()[0]))
    con.execute("pragma wal_checkpoint(truncate)")
    con.commit()
    con.close()
    print("checkpoint 完成")


if __name__ == "__main__":
    main()