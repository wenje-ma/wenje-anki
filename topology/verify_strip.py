# -*- coding: utf-8 -*-
"""验证去冗余是否"显示等价":

  拿 Anki 自己那份 KaTeX 把两个版本都渲染成 HTML,
  去掉 <annotation> (里面只是源码文本) 后逐字节比。
相等 == 卡片上画的完全一样, 哪怕 tex 写法不同 (\\| 与 \\lVert、\\bar 与 \\overline)。
"""
import sys, os, json, subprocess, shutil, tempfile
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki",
                 r"D:\Documents\wenje-anki\topology"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from strip_layout import strip_field, math_spans

SRC = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
MEDIA = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.media\_mdmath_katex.min.js"
NODE = r"C:\Users\wenje\AppData\Local\Doubao\User Data\sandbox_runtime\bases\fa694f517e5995233c80a9a8db5212c2\node\node.exe"
TMP = r"C:\Users\wenje\AppData\Local\Temp"

NODE_SRC = r'''
const fs=require("fs");
const fix=require("D:/Documents/wenje-anki/mdmath/mdmath_mathfix.js");
const katex=require(process.argv[4]);
function html(t){
  let h;
  try{ h=katex.renderToString(t,{displayMode:false,throwOnError:false}); }
  catch(e){ return "ERR:"+e.message; }
  return h.replace(/<annotation[\s\S]*?<\/annotation>/g,"");
}
const pairs=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
const out=pairs.map(p=>[html(fix(p[0])), html(fix(p[1])), fix(p[0]), fix(p[1])]);
fs.writeFileSync(process.argv[3], JSON.stringify(out), "utf8");
'''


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
    js = os.path.join(TMP, "strip_verify_node.js")
    json.dump([[p[1], p[2]] for p in pairs], open(jin, "w", encoding="utf-8"), ensure_ascii=False)
    open(js, "w", encoding="utf-8").write(NODE_SRC)
    subprocess.run([NODE, js, jin, jout, MEDIA], check=True)
    res = json.load(open(jout, encoding="utf-8"))

    bad, err = 0, 0
    for (key, orig, stripped), (ha, hb, ta, tb) in zip(pairs, res):
        if ha.startswith("ERR:"):
            err += 1
            if err <= 3:
                print("渲染报错", key, ha[:100])
        if ha != hb:
            bad += 1
            if bad <= 5:
                print("※", key)
                print("   旧 tex:", ta[:100])
                print("   新 tex:", tb[:100])
                i = 0
                while i < min(len(ha), len(hb)) and ha[i] == hb[i]:
                    i += 1
                print("   旧 html:", ha[max(0, i - 40):i + 60])
                print("   新 html:", hb[max(0, i - 40):i + 60])
    changed = sum(1 for p in pairs if p[1] != p[2])
    print(f"公式段 {len(pairs)}  源文本会变 {changed} 段  渲染报错 {err}  显示不等价 {bad} 段")


if __name__ == "__main__":
    main()