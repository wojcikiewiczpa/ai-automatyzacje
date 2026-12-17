# Transkrypcja rozmów

Na telefonie decyduję, które nagrania zostają u mnie. Z wybranych rozmów tworzę notatki z ustaleniami i kolejnymi krokami.

## Schemat

```mermaid
flowchart LR
  n0["Nagranie · Android"]
  n1["Decyzja · Reguła numeru"]
  n2["Transkrypcja · WhisperX"]
  n3["Notatka · Obsidian"]
  n0 --> n1
  n1 -->|dozwolony lub zgoda| n2 --> n3
  n1 -->|wykluczenie lub odmowa| stop["Plik zostaje na telefonie"]
```

## Uruchomienie przykładu

Python 3.10 lub nowszy. W tym katalogu wykonaj

```sh
python demo.py
```

Sześć ścieżek wyboru, w tym brak decyzji i błędna reguła. Przykład nie uruchamia mikrofonu, webhooka ani transkrypcji.

Najważniejszą decyzję podejmuję, zanim włączę rozpoznawanie mowy. Ten sam telefon służy mi do pracy i rozmów prywatnych. Chcę móc zachować nagranie na urządzeniu bez przekazywania go do dalszego przetwarzania.

## Trzy możliwe ścieżki

- **Numer wykluczony.** Automatyzacja kończy pracę na telefonie. Plik pozostaje na urządzeniu.
- **Numer nieznany.** Telefon pyta mnie o tę konkretną rozmowę. Bez potwierdzenia nie przekazuje nagrania.
- **Numer dozwolony.** Plik trafia do przygotowanego procesu transkrypcji. Reguła techniczna nie zastępuje ustaleń z rozmówcą.

## Od dźwięku do notatki

Reguły wyboru skonfigurowałem na Androidzie. Dopiero po tej decyzji n8n przekazuje zadanie do stacji roboczej. WhisperX przygotowuje transkrypcję z podziałem na mówców. Lokalny model Qwen porządkuje tekst i wydobywa ustalenia. Wynik otwieram w Obsidianie jako plik Markdown.

## Kiedy uznaję plik za dostarczony

W wersji 6.1 usunąłem pośredni etap synchronizacji przez dysk w chmurze. Telefon wysyła zatwierdzone nagranie prosto do n8n. Po drodze może zaniknąć zasięg, dlatego oddzielam próbę wysyłki od zapisu potwierdzenia.

| Zdarzenie | Reakcja telefonu | Stan pliku |
| --- | --- | --- |
| Numer wykluczony | Kończę przed żądaniem HTTP | Tylko lokalnie |
| Obcy numer | Czekam na decyzję | Wstrzymany |
| Przejściowy błąd sieci | Dopuszczam do dwóch ponowień przez curl | Bez potwierdzenia |
| Odpowiedź HTTP 200 | Dopisuję wpis do dziennika przesłanych plików | Odebrany przez n8n |

Potwierdzenie odbioru nie oznacza jeszcze gotowej notatki. WhisperX i Qwen mogą nadal przetwarzać materiał. Dzięki temu łatwiej ustalić, czy szukać problemu w telefonie, na łączu czy na stacji roboczej.

## Gdzie trafi notatka

1. **Nazwa firmy w opisie kontaktu.** Sprawdzam, czy zapis w nawiasie wskazuje jeden folder.
2. **Lokalna baza SQLite.** Gdy brakuje jednoznacznego oznaczenia, szukam powiązania w bazie i sprawdzam kolizje nazw.
3. **Kolejka do przejrzenia.** Konflikt lub brak dopasowania kończy się wpisem do Inboxu. Blokada zapisu przez `fcntl` chroni przed równoległą modyfikacją. Skrót SHA-256 pomaga wykryć ponownie zgłoszone zdarzenie.

```text
Przykład syntetyczny
Numer          nieznany → zgoda
Odbiór         HTTP 200
Transkrypcja   2 mówców
Folder         2 dopasowania → Inbox
```

## Co trzeba sprawdzić

Przykładowa rozmowa kończy się słowami „Próbki dostarczymy w piątek, a wy potwierdzicie termin testu”. Jeżeli model pomyli mówców, zadanie trafi do niewłaściwej osoby. W notatce osobno sprawdzam, kto dostarcza próbki, kto potwierdza termin i czy padła konkretna data.

[Powrót do zbioru](https://github.com/wojcikiewiczpa/ai-automatyzacje)
