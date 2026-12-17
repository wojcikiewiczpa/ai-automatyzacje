"""Symulacja warstw połączenia. Nie wykonuje połączeń ani poleceń."""


def review(device, network, service, key, permission):
    for ok, stage in [(device, "urządzenie"), (network, "sieć prywatna"),
                      (service, "stan usługi"), (key, "tożsamość"),
                      (permission, "uprawnienia użytkownika")]:
        if not ok:
            return "sprawdź: " + stage
    return "warunki spełnione"


assert review(True, True, True, True, True) == "warunki spełnione"
assert review(True, True, True, False, True) == "sprawdź: tożsamość"
for i in range(5):
    flags = [True] * 5
    flags[i] = False
    print(review(*flags))
