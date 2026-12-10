# -*- coding: utf-8 -*-
r"""全库公式段送给 mdmath 的 KaTeX + mathfix 逐段试渲染, 报错即卡面会红.

用法: python render_check.py
口径与 templates.py 的 mdMathToText 一致: 先把 <br> 换成换行, 再从 textContent
(即 HTML 实体已解码) 里抽 $$...$$ 与 $...$, 不这么做会把 &lt; 当成公式内容误报.
"""
import sqlite3, re, json, sys, os, shutil, tempfile, subprocess

sys.stdout.reconfigure(encoding="utf-8")
COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
ADDON = r"C:\Users\wenje\AppData\Roaming\Anki2\addons21\mdmath\assets"
WORK = os.path.join(os.environ["TEMP"], "ktx")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
os.makedirs(WORK, exist_ok=True)
for f in ("katex.min.js", "mathfix.js"):
    shutil.copy2(os.path.join(ADDON, f), os.path.join(WORK, f))

d = tempfile.mkdtemp()
p = os.path.join(d, "c.anki2")
shutil.copy2(COL, p)
if os.path.exists(COL + "-wal"):
    shutil.copy2(COL + "-wal", p + "-wal")
con = sqlite3.connect(p)
spans = []
for nid, f in con.execute("select id, flds from notes").fetchall():
    t = re.sub(r"<br\s*/?>", "\n", f)
    for m in re.finditer(r"\$\$([\s\S]+?)\$\$", t):
        spans.append([nid, "D", m.group(1)])
    rest = re.sub(r"\$\$[\s\S]+?\$\$", "\x00", t)
    for m in re.finditer(r"\$([^$\n\x00]+?)\$", rest):
        spans.append([nid, "I", m.group(1)])
with open(os.path.join(WORK, "spans.js"), "w", encoding="utf-8") as fh:
    fh.write("var SPANS=" + json.dumps(spans, ensure_ascii=False) + ";")

html = r'''<!doctype html><meta charset="utf-8"><div id="out"></div>
<script src="katex.min.js"></script><script src="mathfix.js"></script><script src="spans.js"></script>
<script>
var bad=[],n=0;
SPANS.forEach(function(s){
  n++;
  var tex=s[2].replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&quot;/g,'"').replace(/&#39;/g,"'").replace(/&amp;/g,"&");
  var fixed=window.mdmathFix?window.mdmathFix(tex):tex;
  try{ katex.renderToString(fixed,{throwOnError:true,displayMode:(s[1]==="D")}); }
  catch(e){ if(bad.length<25) bad.push(s[0]+" "+(s[1]==="D"?"$$":"$")+" "+tex.slice(0,80)+" || "+String(e.message||e).slice(0,70)); }
  if(bad.length>=25) bad.push(null);
});
var real=bad.filter(Boolean);
document.getElementById("out").textContent="spans "+n+"  errors "+(bad.includes(null)?">=25":real.length)+"\n"+real.join("\n");
</script>'''
open(os.path.join(WORK, "check.html"), "w", encoding="utf-8").write(html)
out = subprocess.run([EDGE, "--headless", "--disable-gpu", "--dump-dom",
                      "file:///" + WORK.replace("\\", "/") + "/check.html"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
i = out.find('<div id="out">')
body = out[i:i + 2400].replace("&gt;", ">").replace("&lt;", "<").replace("&amp;", "&").replace("&quot;", '"')
print(body)
sys.stdout.flush()
