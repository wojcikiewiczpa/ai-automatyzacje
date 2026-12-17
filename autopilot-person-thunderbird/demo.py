"""Dobór źródła i przygotowanie szkicu MIME w pamięci."""
import sqlite3
from email.message import EmailMessage

db = sqlite3.connect(":memory:")
db.execute("create table docs (topic text, version integer, fragment text)")
db.executemany("insert into docs values (?,?,?)", [
    ("eksport", 1, "Tylko wydruk."),
    ("eksport", 2, "Tabelę wyników można wyeksportować do CSV."),
    ("wykresy", 2, "Wykres zapisuje się do SVG."),
])


def reference(topic, version):
    row = db.execute("select fragment from docs where topic=? and version=?",
                     (topic, version)).fetchone()
    return row[0] if row else "Brak źródła dla tej wersji."


draft = EmailMessage()
draft["Subject"] = "Przykładowy szkic do weryfikacji"
draft.set_content(reference("eksport", 2) + " Czy chodzi o tabelę, czy o próbki?")
assert "CSV" in draft.get_content() and not draft.get("To")
assert reference("eksport", 3).startswith("Brak")
print(draft.get_content())
db.close()
