# Zdalny dostęp do Windows

Z telefonu łączę się z własną stacją przez prywatną sieć. Oddzielam dostęp do urządzenia od uprawnień użytkownika Windows.

## Schemat

```mermaid
flowchart LR
  n0["Telefon · Android"]
  n1["Sieć · Tailscale"]
  n2["Logowanie · OpenSSH"]
  n3["Sesja · Windows"]
  n0 --> n1 --> n2 --> n3
```

## Uruchomienie przykładu

Python 3.10 lub nowszy. W tym katalogu wykonaj

```sh
python demo.py
```

Symulacja pięciu stanów dostępu bez łączenia się z urządzeniem. Przykład nie odczytuje żadnych kluczy.

## Jak rozdzielam problemy z dostępem

Z telefonu chcę sprawdzić stan długiego zadania bez wystawiania pulpitu Windows do internetu. Używam prywatnej sieci Tailscale i sesji OpenSSH. Dostęp do sieci i logowanie do systemu są osobnymi decyzjami.

| Warstwa | Pytanie diagnostyczne | Przykładowa przyczyna |
| --- | --- | --- |
| Urządzenie | Czy stacja pracuje? | Uśpiony komputer |
| Sieć prywatna | Czy urządzenia są osiągalne? | Niedostępny klient sieci |
| Usługa | Czy serwer SSH działa? | Niepełna instalacja składnika Windows |
| Tożsamość | Czy klucz odpowiada kontu? | Inna lokalizacja pliku kluczy |
| Uprawnienia | Czy mogę odczytać wynik? | Ograniczenia konta użytkownika |

## Dlaczego poprawny klucz może nie wystarczyć

W trakcie konfiguracji spotkałem dwa różne problemy. Pierwszy dotyczył magazynu składników Windows i instalacji usługi. Drugi pojawił się po jej uruchomieniu. Konto należące do grupy administratorów miało odrębne zasady odczytu kluczy. Sprawdzałem więc, który plik jest używany oraz kto może go modyfikować.

## Przykład z pracy mobilnej

Na stacji trwa porządkowanie archiwum. Z telefonu odczytuję stan zadania i ostatni zapis w dzienniku. Jeżeli potrzebna jest zmiana danych, najpierw sprawdzam zakres operacji. Po zakończeniu zamykam sesję. Dane dostępowe i identyfikatory urządzeń pozostają poza przykładem.


[Powrót do zbioru](https://github.com/wojcikiewiczpa/ai-automatyzacje)
