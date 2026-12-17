# Cztery poziomy AI

Dobieram sposób uruchomienia do zadania. Porównuję rozmowę z modelem, przepływ n8n, lokalnego agenta i usługę stale działającą na serwerze.

## Schemat

```mermaid
flowchart LR
  n0["Rozmowa · Czat"]
  n1["Powtarzalna reguła · n8n"]
  n2["Narzędzia · Agent CLI"]
  n3["Stała usługa · Proxmox"]
  x["Dobór sposobu pracy"] --> n0
  x["Dobór sposobu pracy"] --> n1
  x["Dobór sposobu pracy"] --> n2
  x["Dobór sposobu pracy"] --> n3
```

## Uruchomienie przykładu

Python 3.10 lub nowszy. W tym katalogu wykonaj

```sh
python demo.py
```

Cztery przykładowe zadania i dobór trybu pracy. Reguła ilustruje decyzję projektową, bez instalowania agentów.

## Co ma działać po zamknięciu laptopa

Przed wyborem narzędzia pytam, kto uruchomi zadanie, co ma się wydarzyć po awarii i które decyzje mogą poczekać na moją akceptację. Na przykładzie analizy dokumentów różnica wygląda tak.

| Wariant | Kiedy go stosuję | Co sprawdzam |
| --- | --- | --- |
| Czat | Jednorazowe pytanie do dokumentu | Odpowiedź i źródło |
| n8n | Powtarzalny obieg załączników | Kompletność i błędy kroków |
| Agent CLI | Analiza plików i dobór narzędzi | Zakres dostępu i wynik zmian |
| Usługa na serwerze | Obsługa zdarzeń bez otwartego laptopa | Dziennik, powtórzenia i alarmy |

## Dwa środowiska, różne zadania

W prywatnym środowisku na Proxmoxie utrzymuję usługi i automatyzacje. Stacja firmowa z RTX 5090 służy mi m.in. do uruchamiania modeli językowych i przetwarzania dźwięku. Dane oraz automatyzacje obu środowisk utrzymuję oddzielnie.

Jeżeli wystarcza reguła rozpoznająca dwa takie same załączniki, zaczynam od ich porównania. Jeżeli potrzebuję interpretacji treści, przekazuję wybrane fragmenty do modelu. Najpierw ustalam, jakie dane mogą się tam znaleźć.

## Gdzie zatrzymuję automatyzację

Przy odpowiedzi na e-mail ostatnim automatycznym krokiem może być zapis szkicu. Samodzielna obsługa zdarzeń w tle nie oznacza upoważnienia do wysyłki. Kiedy zadanie może zmienić dane albo wpłynąć na rozmowę z klientem, zostawiam w procesie miejsce na sprawdzenie wyniku.


[Powrót do zbioru](https://github.com/wojcikiewiczpa/ai-automatyzacje)
