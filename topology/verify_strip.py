# -*- coding: utf-8 -*-
"""验证去冗余是否"渲染等价":

  mdmathFix(原段)  ==  mdmathFix(去冗余后的段)   ?

两条都要过同一层 mdmathFix, 所以比的是最终送给 KaTeX 的 tex。
只要相等, 卡片显示就一字不差, 哪怕源文本里 \\left 有无不同。
"""
import sys, os, json, subprocess, shutil, tempfile
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki",
                 r"D:\Documents\wenje-anki\topology"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from strip_layout import strip_field, math_spans

SRC = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
NODE = r"C:\Users\wenje\AppData\Local\Doubao\User Data\sandbox_runtime\bases\fa694f517e5995233c80a9a8db5212c2\node\node.exe"
TMP = r"C:\Users\wenje\AppData\Local\Temp"


def main():
    tmpd = tempfile.mkdtemp()
    src = os.path.join(tmpd, "c.anki2")
    shutil.copy2(SRC, src)
    col = Collection(src)
    pairs = []
    for nid in sorted(col.find_notes('deck:"拓扑"')):
        n = col.get_note(nid)
        for fld in ("Front", "Back"):
            text = n[fld]
            stripped, _ = strip_field(text)
            a = [s[2] for s in math_spans(text)]
            b = [s[2] for s in math_spans(stripped)]
            if len(a) != len(b):
                print("段数变了!", nid, fld, len(a), len(b))
                continue
            for i, (x, y) in enumerate(zip(a, b)):
                pairs.append([f"{nid}|{fld}|{i}", x, y])
    col.close()

    jin = os.path.join(TMP, "strip_verify_in.json")
    jout = os.path.join(TMP, "strip_verify_out.json")
    json.dump([[p[1], p[2]] for p in pairs], open(jin, "w", encoding="utf-8"), ensure_ascii=False)
    js = os.path.join(TMP, "strip_verify_node.js")
    open(js, "w", encoding="utf-8").write(
        'const fs=require("fs");const f=require("D:/Documents/wenje-anki/mdmath/mdmath_mathfix.js");'
        'const a=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));'
        'fs.writeFileSync(process.argv[3],JSON.stringify(a.map(p=>[f(p[0]),f(p[1])])),"utf8");')
    subprocess.run([NODE, js, jin, jout], check=True)
    res = json.load(open(jout, encoding="utf-8"))

    bad = 0
    for (key, orig, stripped), (fo, fs_) in zip(pairs, res):
        if fo != fs_:
            bad += 1
            if bad <= 5:
                print("※", key)
                print("   原渲染:", fo[:110])
                print("   新渲染:", fs_[:110])
    changed = sum(1 for p in pairs if p[1] != p[2])
    print(f"公式段 {len(pairs)}  源文本会变 {changed} 段  渲染不等价 {bad} 段")


if __name__ == "__main__":
    main()