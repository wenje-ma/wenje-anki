import sqlite3

db = sqlite3.connect(r"D:\wenje-ma\wenje-anki\vocabulary\data\ecdict.sqlite")
for name, typ in db.execute("select name, type from sqlite_master"):
  print(typ, name)
for row in db.execute("select sql from sqlite_master where type='table'"):
  print(row[0][:600])
  print("-" * 40)
for name, in db.execute("select name from sqlite_master where type='table'"):
  n = db.execute(f"select count(*) from {name}").fetchone()[0]
  print(name, "rows=", n)
