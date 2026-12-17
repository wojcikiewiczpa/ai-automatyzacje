# Monitoring kanałów YouTube

Dwa przepływy w n8n dzielą pracę. Pierwszy wykrywa nowe filmy na obserwowanych kanałach. Drugi zajmuje się transkrypcją i analizą, a wynik wraca do NocoDB.

## Schemat

```mermaid
flowchart LR
  n0["Wybór kanałów · n8n"]
  n1["Nowe filmy · NocoDB"]
  n2["Analiza · Tekst i AI"]
  n3["Zapis wyniku · NocoDB"]
  n0 --> n1 --> n2 --> n3
  n1 -->|znany identyfikator| stop["Pomiń kopię"]
```

## Uruchomienie przykładu

Python 3.10 lub nowszy. W tym katalogu wykonaj

```sh
python demo.py
```

Dwie nowe pozycje, zmieniony tytuł i powtórzenie. Drugie przetworzenie tej samej listy nie dodaje niczego do kolejki.

## Dlaczego rozdzieliłem skanowanie i analizę

Kanał może opublikować film, zmienić jego tytuł albo udostępnić napisy dopiero później. Chcę wiedzieć o materiale nawet wtedy, gdy chwilowo nie da się go opracować. Dlatego w n8n utrzymuję dwa aktywne przepływy z NocoDB pomiędzy nimi.

## Co robi każdy z przepływów

| Część | Wejście | Decyzja | Wynik |
| --- | --- | --- | --- |
| Skaner kanałów | Aktywny kanał lub link z czatu | Czy znam już ten kanał i film? | Nowa pozycja w kolejce lub pominięcie kopii |
| Ekstrakcja i analiza | Pozycja z kolejki lub pojedynczy link | Czy istnieje wpis, który można uzupełnić? | Zapis wyniku i ewentualne powiadomienie |

## Ten sam film pod dwoma tytułami

Wyobraź sobie, że rano film nazywa się „Buduję agenta”, a po południu „Buduję agenta z pamięcią”. Porównanie tytułów wskazałoby dwie pozycje. Zostawiam jeden wpis, bo identyfikator filmu się nie zmienił.

```text
Przykład na danych fikcyjnych
W bazie      film-A
Po skanie    film-A, film-B, film-B, film-C
Do analizy   film-B, film-C
```

## Co zatwierdzam sam

Zapis do kolejki daje mi materiał do przejrzenia. Przed poleceniem filmu sprawdzam, czy pokazana metoda daje się odtworzyć i czy autor omawia jej ograniczenia. Rejestr kanałów, robocze notatki oraz transkrypcje pozostają prywatne.


[Powrót do zbioru](https://github.com/wojcikiewiczpa/ai-automatyzacje)
