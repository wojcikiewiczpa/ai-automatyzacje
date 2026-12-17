# Asystent poczty

Zaznaczam pytanie w Thunderbirdzie. Asystent wyszukuje fragmenty dokumentacji i przygotowuje szkic. Treść i źródła sprawdzam przed wysłaniem.

## Schemat

```mermaid
flowchart LR
  n0["Pytanie · Thunderbird"]
  n1["Wybór źródeł · SQLite"]
  n2["Szkic · Kontekst PDF"]
  n3["Moja weryfikacja · Plik EML"]
  n0 --> n1 --> n2 --> n3
```

## Uruchomienie przykładu

Python 3.10 lub nowszy. W tym katalogu wykonaj

```sh
python demo.py
```

Dobór instrukcji po temacie i wersji oraz utworzenie szkicu MIME w pamięci. Przykład nie łączy się z pocztą i nie uruchamia modelu.

Kiedy ktoś pyta o jedną funkcję urządzenia, najwięcej czasu zajmuje często znalezienie właściwej wersji instrukcji. Dlatego zbudowałem asystenta, który zaczyna od zaznaczonego pytania w Thunderbirdzie.

## Od zaznaczenia do źródła

Załóżmy, że dostaję pytanie „Czy po zakończeniu pomiaru mogę wyeksportować dane do CSV?”. Zaznaczam ten fragment i naciskam **Ctrl + Alt + P**. Asystent dobiera jeden z ośmiu obszarów tematycznych, a następnie szuka dokumentów związanych z pytaniem.

W lokalnej bazie SQLite przechowuję powiązania między tematami i dokumentacją. Ten sposób dobierania kontekstu nazywam Graph RAG. Model dostaje wybrane fragmenty PDF. Mogę wrócić do nich i sprawdzić, czy odpowiedź rzeczywiście wynika z instrukcji.

## Jak zawężam kontekst

| Element | Jego rola | Przykład pomyłki |
| --- | --- | --- |
| Zaznaczenie | Określa zakres pytania | Cytat ze starszego wątku |
| Domena | Zawęża zbiór dokumentów | Podobna nazwa innej funkcji |
| Relacje w SQLite | Łączą temat z instrukcją | Niewłaściwa wersja produktu |
| PDF | Dostarcza fragment do weryfikacji | Eksport tabeli zamiast próbek |
| Szkic EML | Oddaje mi edycję i wysyłkę | Odpowiedź bez zastrzeżenia |

Wyszukiwarka i model rozwiązują różne części problemu. Gdy w źródłach brakuje informacji o próbkach, dalsze rozbudowywanie polecenia dla modelu nie uzupełni instrukcji. Potrzebuję innego źródła albo dodatkowego pytania.

## Szkic z miejscem na wątpliwość

W przykładzie instrukcja opisuje eksport tabeli wyników, a pytanie może dotyczyć pełnego przebiegu czasowego. Przydatna odpowiedź zaczyna się od doprecyzowania zakresu.

> Instrukcja opisuje zapis tabeli wyników do CSV. Czy potrzebują Państwo tej tabeli, czy wszystkich próbek z pomiaru?

## Co zostaje po mojej stronie

Otwieram lokalny szkic EML. Sprawdzam wersję oprogramowania, fragment źródłowy, adresata i treść. Jeżeli źródło dotyczy innej wersji, poprawiam odpowiedź lub dopytuję. Dopiero wtedy sam wysyłam wiadomość.

Pytanie i fragment instrukcji są fikcyjne. W przykładzie nie ma dostępu do skrzynki ani możliwości wysyłki.


[Powrót do zbioru](https://github.com/wojcikiewiczpa/ai-automatyzacje)
