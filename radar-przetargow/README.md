# Radar przetargów

Łączę raporty z dwóch źródeł, usuwam powtórki i z pomocą lokalnego AI wybieram ogłoszenia, którym warto się przyjrzeć.

## Schemat

```mermaid
flowchart LR
  n0["Dwa raporty · Python"]
  n1["Usunięcie powtórek · Reguły"]
  n2["Ocena przez AI · Ollama"]
  n3["Lista do sprawdzenia · HTML i EML"]
  n0 --> n1 --> n2 --> n3
```

## Uruchomienie przykładu

Python 3.10 lub nowszy. W tym katalogu wykonaj

```sh
python demo.py
```

Porównanie tytułu i organizatora w pięciu rekordach zachowuje zmianę daty. Używam dwóch funkcji normalizujących z parsera i małej próbki zamiast pełnej skrzynki. Skrócony klucz może połączyć podobne nazwy, więc wymaga kontroli.

Dwa poranne raporty mogą dotyczyć tego samego postępowania. Jeżeli przeczytam oba od początku, stracę czas. Jeżeli po prostu usunę drugi wpis, mogę przegapić zmianę terminu. Od tej różnicy zacząłem budowę radaru.

## Kiedy powtórka jest ważna

W przykładzie opisowym każdy raport zawiera cztery wpisy. W obu pojawia się zakup rejestratora. To samo postępowanie, ta sama treść. Powtarza się też ogłoszenie o stanowisku do badań drgań, ale w drugim raporcie zamawiający przesunął termin z 12 na 19 maja.

**Chcę zobaczyć jedną sprawę z historią zmiany.** Gdy wracam do dokumentacji, muszę wiedzieć, dlaczego ogłoszenie ponownie trafiło na moją listę.

## Co powierzam regułom

Napisałem w Pythonie parser dwóch formatów HTML. Zamiast prosić model o interpretowanie całego maila, najpierw wydobywam tytuł, organizatora, opis i odnośnik. Porządkuję zapis i porównuję tytuł razem z organizatorem. Sam tytuł to za mało. Dwie różne instytucje mogą szukać „systemu pomiarowego”.

Po połączeniu wpisów oddzielam treść bez zmian od aktualizacji. Proste reguły pozwalają odsiać część spraw przed analizą językową. Zachowuję powiązanie ze źródłem, bo skrócony opis bywa urwany dokładnie tam, gdzie zaczyna się istotny wymóg.

## Co stanie się z kolejnym wpisem

| Dane wejściowe | Decyzja | Co widzę w raporcie |
| --- | --- | --- |
| Ten sam tytuł, organizator i termin | Łączę kopie | Jedna sprawa |
| Zmiana z 12 na 19 maja | Zachowuję aktualizację | Obie daty i źródło |
| Ten sam tytuł, inny organizator | Rozdzielam sprawy | Dwie pozycje |
| Niepełny opis | Kieruję do sprawdzenia | Pytanie do specyfikacji |

## Po co mi lokalny model

Słowo „pomiar” może oznaczać dostawę aparatury, zlecenie usługi albo fragment większej inwestycji budowlanej. Tu przydaje się interpretacja całego opisu. Model dostaje wstępnie wybrane pozycje i rozpoznaje przedmiot zamówienia. Dla najciekawszych kandydatów mogę uruchomić dokładniejszą analizę dokumentacji.

Wariant lokalny sprawdziłem na stacji z kartą **RTX 5090**, z modelem uruchomionym przez Ollamę. Sam odczyt raportów i porównanie pól działają niezależnie od modelu. Jeżeli etap AI zawiedzie, mogę wrócić do listy po filtracji i przejrzeć ją ręcznie.

## Co dostaję do sprawdzenia

W tym przykładzie zostają dwa tematy.

- **Stanowisko do badań drgań.** Termin się zmienił. Otwieram aktualny dokument, sprawdzam zakres dostawy i wymagania odbiorowe.
- **Rejestrator pomiarowy.** W skrócie brakuje informacji o liczbie kanałów. Szukam jej w specyfikacji, zanim przekażę temat dalej.

Generator składa raport HTML i szkic wiadomości EML. Mogę zweryfikować źródła i poprawić opis przed udostępnieniem. Decyzję o udziale w postępowaniu podejmuje człowiek.

## Jak sprawdzam jakość

Gdybym oceniał radar wyłącznie po długości listy, najlepszy wynik dawałaby pusta lista. Dlatego przy porównaniu z ręcznym przeglądem liczą się przede wszystkim pominięte szanse i zgubione aktualizacje. Osobno warto zmierzyć czas od otwarcia raportu do decyzji.

Liczby w demonstracji pochodzą z wymyślonych ogłoszeń. Potwierdziłem działanie parsera, przygotowanie raportu i próbę lokalnego wnioskowania. Nie mam jeszcze pomiaru oszczędności czasu w codziennej pracy ani potwierdzenia, że każdy przebieg odbywa się lokalnie.


[Powrót do zbioru](https://github.com/wojcikiewiczpa/ai-automatyzacje)
