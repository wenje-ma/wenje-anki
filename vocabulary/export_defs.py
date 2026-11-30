import csv
import openpyxl

ROOT = r"D:\wenje-ma\wenje-anki\vocabulary\data"
wb = openpyxl.load_workbook(ROOT + r"\NGSL_12_def_en.xlsx", read_only=True)
ws = wb.active
rows = []
for word, definition in ws.iter_rows(min_row=2, values_only=True):
  if word:
    rows.append((str(word).strip(), str(definition or "").strip().replace("\n", " ")))
wb.close()
with open(ROOT + r"\NGSL_12_def_en.tsv", "w", encoding="utf-8", newline="") as f:
  for w, d in rows:
    f.write(f"{w}\t{d}\n")
print("EXPORTED", len(rows))
