import re
import sys

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki

anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

sys.stdout.reconfigure(encoding="utf-8")

PATH = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "NGSL+NAWL"
DESC_WORD = "descendent"
DESC_DEF = "a person who comes from a particular family; going or coming down"

col = Collection(PATH)
nids = col.find_notes(f'deck:"{DECK}"')
changed = 0
for nid in nids:
  n = col.get_note(nid)
  a = n["Answer"]
  a2 = a.replace("\\n", " ").replace("ә", "ə")
  a2 = re.sub(r"undefined\s*·\s*", "", a2)
  if n["Word"].strip().lower() == DESC_WORD:
    a2 = re.sub(r'<div class="def">.*?</div>', f'<div class="def">{DESC_DEF}</div>', a2, flags=re.S)
  if a2 != a:
    n["Answer"] = a2
    col.update_note(n)
    changed += 1
print("PATCHED", changed)
col.close()
