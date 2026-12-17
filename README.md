# AI i automatyzacje w praktyce

Pokazuję, jak rozkładam zadania zespołu technicznego na reguły, pracę modelu i decyzje człowieka. Każdy katalog zawiera opis, schemat i niezależny przykład na fikcyjnych danych.

| Projekt | Zakres |
| --- | --- |
| [Radar przetargów](./radar-przetargow/) | Raport z odsyłaczami i lista spraw do oceny |
| [Transkrypcja rozmów](./selektywna-transkrypcja-android/) | Notatka w Obsidianie albo plik na telefonie |
| [Asystent poczty](./autopilot-person-thunderbird/) | Szkic EML z kontekstem z dokumentacji |
| [Archiwum Thunderbirda](./baza-maili-referencyjnych-thunderbird/) | Lokalny indeks odpowiedzi z kontrolą poufności |
| [Cztery poziomy AI](./cztery-poziomy-agentow-ai/) | Dobór wykonania do zadania i zakresu odpowiedzialności |
| [Zdalny dostęp do Windows](./bezhaslowy-tunel-ssh-tailscale-windows/) | Terminal na własnej stacji dostępny z telefonu |
| [Monitoring kanałów YouTube](./youtube-agenci-n8n/) | Lista nowych materiałów i osobna kolejka do analizy |
| [Antigravity Sync](./antigravity-sync/) | Wykrycie konfliktu przed nadpisaniem nowszej sesji |

## Jak uruchomić przykłady

Wybierz katalog i uruchom `python demo.py` w Pythonie 3.10 lub nowszym. Używam wyłącznie biblioteki standardowej. Przykład wyszukiwania pełnotekstowego wymaga SQLite z FTS5. Każdy przykład sprawdza wynik za pomocą asercji.

## Zakres publiczny

Udostępniam fragmenty rozwiązań i modele decyzji. Dane wejściowe są fikcyjne. W repozytorium nie ma eksportów n8n, konfiguracji infrastruktury, danych klientów ani historii korespondencji.

## Zgłaszanie uwag

W zgłoszeniu podaj nazwę projektu, wersję Pythona, kroki i spodziewany wynik. Użyj danych przykładowych.
