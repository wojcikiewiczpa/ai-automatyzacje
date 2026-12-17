# Archiwum Thunderbirda

Z lokalnej kopii poczty buduję indeks własnych odpowiedzi. Szukam po treści i aktualności, a do szkicu wybieram tylko fragmenty, które mogę wykorzystać.

## Schemat

```mermaid
flowchart LR
  n0["Kopia lokalna · MBOX"]
  n1["Czyszczenie · SHA-256"]
  n2["Wyszukanie · SQLite FTS5"]
  n3["Dobór przykładu · Kontrola treści"]
  n0 --> n1 --> n2 --> n3
```

## Uruchomienie przykładu

Python 3.10 lub nowszy. W tym katalogu wykonaj

```sh
python demo.py
```

Deduplikacja przez SHA-256 i wyszukanie dwóch pasujących odpowiedzi. Wymaga Pythona z SQLite FTS5. W tej próbce pomijam załączniki oraz dane osobowe.

## Dlaczego zacząłem od lokalnego archiwum

Kiedy dostaję podobne pytanie po kilku miesiącach, chcę sprawdzić, co już wyjaśniłem i jak to ująłem. W folderach Thunderbirda wracają te same cytaty, podpisy i przekazane wątki. Proste wyszukiwanie po słowie zwraca wiele kopii tej samej wypowiedzi.

Pracowałem na lokalnym archiwum o rozmiarze około **1 GB**. Czytam pliki MBOX w trybie tylko do odczytu. Budowa indeksu nie wymaga modyfikacji poczty na serwerze.

## Jak buduję indeks

| Etap | Mechanizm | Dlaczego ma znaczenie |
| --- | --- | --- |
| Odczyt | Parser wiadomości MBOX | Oddziela treść od części technicznych |
| Oczyszczanie | Usuwanie stopek i cytatów | Ogranicza wpływ tekstu rozmówcy |
| Deduplikacja | Skrót SHA-256 | Wykrywa kopie w kilku folderach |
| Klasyfikacja | Temat i branża | Zawęża zbiór odpowiedzi |
| Wyszukiwanie | SQLite FTS5 i data | Łączy zgodność tekstu ze świeżością |

## Co trafia do szkicu po rozmowie

Gdy w notatce pojawia się temat sposobu montażu czujnika, szukam odpowiedzi na podobne pytanie. Przed wykorzystaniem fragmentu oddzielam styl i sposób argumentacji od danych pojedynczej sprawy. Ustalenia, warunki handlowe i dane odbiorcy wymagają niezależnej kontroli.

```text
Przykład syntetyczny
Pytanie    Jak przygotować powierzchnię pod czujnik?
Wyniki     3 fragmenty → 1 powtórzenie
Decyzja    Sprawdzić typ mocowania przed odpowiedzią
```

## Rozdzielenie pracy na GPU i wyszukiwarki

Klasyfikację większej partii mogę wykonać na stacji z RTX 5090. Samo odszukanie gotowego wzorca jest zadaniem indeksu. Przy bieżącym dopływie danych z n8n sprawdzam dostępność usługi przed zleceniem pracy modelowi. Gdy nie mam pewności, czy wolno użyć materiału, zatrzymuję go do sprawdzenia.


[Powrót do zbioru](https://github.com/wojcikiewiczpa/ai-automatyzacje)
