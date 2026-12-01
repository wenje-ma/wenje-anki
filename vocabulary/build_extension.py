import csv
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / "data" / "ecdict-repo" / "stardict.db"
GR = ROOT / "data" / "NGSL_GR_10_rank.csv"
OUT = ROOT / "extension.tsv"

PAT = re.compile(r"^[a-z]{3,}$")
DOMAIN = re.compile(r"(?:[a-z]{1,5}\.\s*)?\[")
REP = {"；": "; ", "，": ", ", "、": ", ", "：": ": ", "！": "! ", "？": "? ",
       "（": " (", "）": ") ", "【": " [", "】": "] ", "〔": " (", "〕": ") ",
       "…": "...", "　": " "}
BLOCK = {
  "shit", "shits", "shitty", "fuck", "fucked", "fucking", "fucks", "fucker",
  "bitch", "bitches", "bastard", "asshole", "assholes", "damn", "dammit",
  "cunt", "cunts", "dick", "dicks", "cock", "cocks", "piss", "pissed",
  "whore", "whores", "slut", "sluts", "nigger", "niggers", "nigga", "faggot",
  "fag", "retard", "retarded", "rape", "raped", "raping", "porn", "porno",
  "penis", "penises", "vagina", "vaginas", "testicle", "testicles",
  "masturbate", "masturbation", "orgasm", "orgasms", "semen", "naked",
  "nude", "nudes", "sexual", "intercourse", "prostitute", "prostitutes",
  "anal", "anus", "rectum", "sperm", "horny", "tits", "titty", "boobs",
  "erotic", "pube", "pubes", "scrotum", "ass", "asses", "arse", "bum",
  "bugger", "wanker", "prick", "knob", "balls", "boob", "nipple",
  "nipples", "titties", "dyke", "sodomy", "incest", "seduce", "seduced",
}
CN_BLOCK = ("肏", "屄", "婊", "娼", "妓", "阴茎", "阴道", "性交", "肛", "淫",
            "屁眼", "乳头", "精液", "淫荡", "强奸", "傻逼", "操你")

DECK = "en"
BANDS = [
  ("band-5000", "NGSL-GR 1.0", None, None),
  ("band-8000", "ECDICT COCA", 5000, 8000),
  ("band-12000", "ECDICT COCA", 8000, 12000),
]


def deck_words():
  words = set()
  with open(ROOT / "ngsl_nawl.tsv", encoding="utf-8", newline="") as f:
    for row in csv.reader(f, delimiter="\t"):
      if row:
        words.add(row[0].strip().lower())
  return words


def is_inflection(word, cur):
  cands = set()
  if word.endswith("ies"):
    cands.add(word[:-3] + "y")
  if word.endswith("es"):
    cands.add(word[:-2])
  if word.endswith("s") and not word.endswith("ss"):
    cands.add(word[:-1])
  if word.endswith("ed"):
    cands.update((word[:-2], word[:-1], word[:-3] if len(word) > 4 and word[-3] == word[-4] else ""))
  if word.endswith("ing"):
    cands.update((word[:-3], word[:-3] + "e"))
    if len(word) > 5 and word[-4] == word[-5]:
      cands.add(word[:-4])
  cands.discard("")
  for base in cands:
    row = cur.execute("select frq from stardict where word = ?", (base,)).fetchone()
    if row and row[0]:
      return True
  return False


def norm(text):
  text = text.replace("\\r", "").replace("\\n", "")
  for a, b in REP.items():
    text = text.replace(a, b)
  return re.sub(r" {2,}", " ", text).strip()


def clean_cn(text):
  lines = [norm(l) for l in (text or "").split("\n")]
  lines = [l for l in lines if l]
  keep = [l for l in lines if not DOMAIN.match(l)]
  if not keep:
    keep = [l for l in lines if not l.startswith("[")]
  return "<br>".join(keep)


def block_html(phonetic):
  ph = (phonetic or "").strip().strip("/")
  if not ph:
    return ""
  return '<div class="ph">/%s/</div>' % ph


def fetch(cur, word):
  return cur.execute(
    "select word, phonetic, definition, translation, frq, bnc, exchange from stardict where word = ?", (word,)
  ).fetchone()


def usable(row):
  word, ph, df, tr, frq, bnc, ex = row
  if not PAT.match(word) or word in BLOCK:
    return False
  if (ex or "").startswith("0:"):
    return False
  cn = clean_cn(tr)
  if not cn:
    return False
  if any(k in cn for k in CN_BLOCK):
    return False
  return True


def main():
  cur = sqlite3.connect("file:%s?mode=ro" % str(DB).replace("\\", "/"), uri=True).cursor()
  seen = deck_words()
  rows = []

  gr = list(csv.DictReader(open(GR, encoding="utf-8-sig", newline="")))
  for r in gr:
    w = r["Word"].strip().lower()
    if w in seen:
      continue
    row = fetch(cur, w)
    if not row or not usable(row):
      continue
    if is_inflection(w, cur):
      continue
    rows.append((w, block_html(row[1]), clean_cn(row[3]), BANDS[0][0], DECK))
    seen.add(w)

  for tag, label, lo, hi in BANDS[1:]:
    cands = cur.execute(
      "select word, phonetic, definition, translation, frq, bnc, exchange from stardict "
      "where frq > ? and frq <= ? and translation is not null and translation != ''",
      (lo, hi),
    ).fetchall()
    cands.sort(key=lambda r: r[4])
    for row in cands:
      w = row[0]
      if w in seen or not usable(row):
        continue
      if is_inflection(w, cur):
        continue
      rows.append((w, block_html(row[1]), clean_cn(row[3]), tag, DECK))
      seen.add(w)

  with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerows(rows)
  for tag, _, _, _ in BANDS:
    print("%-12s %d" % (tag, sum(1 for r in rows if r[3] == tag)))
  print("TOTAL", len(rows))


if __name__ == "__main__":
  main()
