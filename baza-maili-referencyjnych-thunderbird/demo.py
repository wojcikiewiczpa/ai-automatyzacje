"""Indeks pełnotekstowy przykładowych odpowiedzi w pamięci."""
import hashlib
import sqlite3

texts = ["Montaż czujnika na uchwycie.", "Montaż czujnika na uchwycie.",
         "Czy interesuje Państwa eksport próbek?", "Montaż z użyciem adaptera."]
unique = {hashlib.sha256(t.encode()).hexdigest(): t for t in texts}
db = sqlite3.connect(":memory:")
db.execute("create virtual table answers using fts5(body)")
db.executemany("insert into answers values (?)", ((s,) for s in unique.values()))
rows = db.execute("select body from answers where answers match ? order by rank",
                  ("montaż",)).fetchall()
assert len(unique) == 3 and len(rows) == 2
for row in rows:
    print(row[0])
db.close()
