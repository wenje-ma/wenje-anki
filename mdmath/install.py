# -*- coding: utf-8 -*-
"""把 mdmath_mathfix.js 装进 Anki: 拷进 collection.media, 并给 mdmath 的
qfmt / afmt 打上引用与调用。

不装的话 mdmath 卡片照样能显示, 只是不享受"括号自动放缩 / 重音自动加宽 /
`<字母` 补空组"这三条待遇; 装了以后库里存的仍是原始 TeX, 不改字段。

用法:
    python install.py           只显示要改什么, 不动库
    python install.py --apply   真装 (先自动备份 collection.anki2)

幂等: 已经装过就什么也不做。
"""
import sys, os, shutil, datetime
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_JS = os.path.join(HERE, "mdmath_mathfix.js")
COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
COLL_MEDIA = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.media"
MEDIA_NAME = "_mdmath_mathfix.js"
NT_NAME = "mdmath"

ANCHOR = "<script>\n(function(){"
NEW_HEAD = (
    '<script src="%s"></script>\n'
    "<script>\n(function(){\n"
    "  var fixTex=function(t){return (window.mdmathFix?window.mdmathFix(t):t);};" % MEDIA_NAME
)
OLD_PUSH_D = "ph.push({tex:p,dis:true})"
NEW_PUSH_D = "ph.push({tex:fixTex(p),dis:true})"
OLD_PUSH_I = "ph.push({tex:p,dis:false})"
NEW_PUSH_I = "ph.push({tex:fixTex(p),dis:false})"


def patch(src):
    if MEDIA_NAME in src and "fixTex" in src:
        return src, "already"
    if OLD_PUSH_D not in src or OLD_PUSH_I not in src:
        return src, "unexpected"
    if ANCHOR not in src:
        return src, "unexpected"
    out = src.replace(ANCHOR, NEW_HEAD, 1)
    out = out.replace(OLD_PUSH_D, NEW_PUSH_D).replace(OLD_PUSH_I, NEW_PUSH_I)
    return out, "patched"


def main():
    global COLL, COLL_MEDIA
    apply = "--apply" in sys.argv
    if "--collection" in sys.argv:
        COLL = sys.argv[sys.argv.index("--collection") + 1]
    if "--media" in sys.argv:
        COLL_MEDIA = sys.argv[sys.argv.index("--media") + 1]
    if apply:
        stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        bak = COLL + ".bak" + stamp
        shutil.copy2(COLL, bak)
        print("备份:", bak)

    col = Collection(COLL)
    nt = col.models.by_name(NT_NAME)
    if nt is None:
        sys.exit("找不到笔记类型 " + NT_NAME)
    changed = 0
    for t in nt["tmpls"]:
        for key in ("qfmt", "afmt"):
            new, how = patch(t[key])
            print(f"{t['name']}/{key}: {how}, {len(t[key])} -> {len(new)} 字符")
            if apply and how == "patched":
                t[key] = new
                changed += 1
    if apply and changed:
        col.models.update_dict(nt)
        print("模板已写入, 改", changed, "处")
    col.close()

    dst = os.path.join(COLL_MEDIA, MEDIA_NAME)
    print("媒体文件:", dst, "->", "已存在" if os.path.exists(dst) else "待拷贝")
    if apply:
        shutil.copy2(SRC_JS, dst)
        print("已拷贝", os.path.getsize(dst), "字节")
    else:
        print("(dry-run, 未写库未拷贝)")


if __name__ == "__main__":
    main()