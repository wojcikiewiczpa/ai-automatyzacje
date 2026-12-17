# Antigravity Sync

Wersja 8 pozwala mi kontynuować pracę na drugiej maszynie, gdy pierwsza jest już wyłączona. Przed zapisem sprawdzam, czy w międzyczasie nikt nie zmienił pliku.

## Schemat

```mermaid
flowchart LR
  n0["Stan lokalny · PowerShell"]
  n1["Różnice · Manifest"]
  n2["Kontrola wersji · Python"]
  n3["Odbiór · Proxmox"]
  n0 --> n1 --> n2 --> n3
  n2 -->|konflikt| stop["Przerwij zapis"]
```

## Uruchomienie przykładu

Python 3.10 lub nowszy. W tym katalogu wykonaj

```sh
python demo.py
```

Odrzucenie zapisu z nieaktualną wersją i wykrycie uszkodzonej treści. To model w pamięci, bez serwera i pracy wielowątkowej.

## Jak unikam konfliktu między urządzeniami

Część sesji Antigravity zaczynam na jednym komputerze, a kończę na drugim. Zwykła kopia katalogu działa tylko do momentu, w którym oba urządzenia zmienią ten sam plik. Wtedy data modyfikacji niewiele mi mówi o tym, która wersja zawiera potrzebny fragment rozmowy.

## Manifest i warunek zapisu

W wersji 8 klient korzysta z PowerShella, a serwer z Pythona. Zanim klient wyśle zmiany, zapamiętuje wersję pliku z manifestu. Przy zapisie serwer porównuje oczekiwaną wersję z aktualną. Ten mechanizm nazywa się compare-and-swap.

| Odczyt klienta | Stan serwera przy zapisie | Reakcja |
| --- | --- | --- |
| Wersja A | Wersja A | Przyjmij nową treść po sprawdzeniu integralności |
| Wersja A | Wersja B | Zgłoś konflikt i zatrzymaj zapis |
| Wersja A | Wersja A, uszkodzony transfer | Odrzuć niezgodną zawartość |

## Jak sprawdzam obsługę konfliktu

Na dwóch fikcyjnych kopiach odczytuję ten sam stan. Najpierw zapisuję zmianę z komputera B. Potem próbuję zapisać z komputera A, który wciąż pamięta pierwotną wersję. Poprawnym wynikiem próby jest odmowa nadpisania pliku B.

Taki test można wykonać bez dostępu do rzeczywistych sesji. Fragmenty rozmów, konfiguracja urządzeń i dane logowania pozostają poza przykładem.


[Powrót do zbioru](https://github.com/wojcikiewiczpa/ai-automatyzacje)
