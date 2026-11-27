import csv
import openpyxl

ROOT = r"D:\wenje-ma\wenje-anki\vocabulary\data"

wb = openpyxl.load_workbook(ROOT + r"\NGSL_12_def_en.xlsx", read_only=True)
ws = wb.active
print("SHEET", ws.title, "rows", ws.max_row, "cols", ws.max_column)
for i, row in enumerate(ws.iter_rows(values_only=True)):
  print(row)
  if i > 4:
    break
wb.close()

with open(ROOT + r"\NAWL_12_def_en.csv", encoding="utf-8-sig", newline="") as f:
  rows = list(csv.DictReader(f))
print("NAWL_ROWS", len(rows))
print(rows[0])
