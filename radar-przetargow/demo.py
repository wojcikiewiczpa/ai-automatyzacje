"""Porównanie ogłoszeń na neutralnych danych demonstracyjnych."""
import re
from collections import defaultdict

def _clean_ws(s: str) -> str:
    return re.sub('\\s+', ' ', s or '').strip()

def _normalize_key(organizer: str, title: str) -> str:
    org = re.sub('[^a-ząćęłńóśźż0-9 ]', ' ', organizer.lower())
    org = re.sub('\\b(sp\\s*z\\s*o\\s*o|spółka\\s+z\\s+ograniczoną\\s+odpowiedzialnością|s\\s*a|spółka\\s+akcyjna|oddział|im\\s+\\w+|we\\s+\\w+|w\\s+\\w+|z\\s+siedzibą.*)\\b', ' ', org)
    org = _clean_ws(org)[:32]
    tit = title.lower()
    tit = re.sub('^(zmiana treści\\s*|zapytanie ofertowe\\s*|zapytanie na\\s*|wyłonienie wykonawcy\\s+(w\\s+zakresie|na)\\s*)', '', tit)
    tit = re.sub('\\b[a-z]{1,6}[-/\\.][a-z0-9\\-/\\.]{3,25}\\b', ' ', tit)
    tit = re.sub('^(zakup\\s+i\\s+dostawa|zakup,\\s*dostawa|dostawa|zakup)\\s*[:\\-–]*\\s*', '', tit)
    tit = re.sub('[^a-ząćęłńóśźż0-9 ]', ' ', tit)
    tit = _clean_ws(tit)[:45]
    return f'{org}||{tit}'

reports = [
    ("Laboratorium Alfa", "Dostawa rejestratora", "12 maja"),
    ("Laboratorium Alfa", "Dostawa rejestratora", "12 maja"),
    ("Pracownia Beta", "Stanowisko testowe", "12 maja"),
    ("Pracownia Beta", "Stanowisko testowe", "19 maja"),
    ("Pracownia Gamma", "Stanowisko testowe", "19 maja"),
]
grouped = defaultdict(set)
for owner, title, deadline in reports:
    grouped[_normalize_key(owner, title)].add(deadline)

assert len(grouped) == 3
assert len(grouped[_normalize_key("Pracownia Beta", "Stanowisko testowe")]) == 2
for key, dates in grouped.items():
    print(key, sorted(dates), "zmiana" if len(dates) > 1 else "bez zmian")
