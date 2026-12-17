"""Lokalny wybór nagrania. Brak wejścia audio i ruchu sieciowego."""


def select(route, permission=None):
    if route == "dozwolony":
        return "do transkrypcji"
    if route == "nieznany":
        if permission is None:
            return "zapytaj"
        if permission is True:
            return "do transkrypcji"
    return "tylko na telefonie"


for route, permission, expected in [
    ("wykluczony", True, "tylko na telefonie"),
    ("nieznany", None, "zapytaj"),
    ("nieznany", False, "tylko na telefonie"),
    ("nieznany", True, "do transkrypcji"),
    ("dozwolony", None, "do transkrypcji"),
    ("błędna reguła", True, "tylko na telefonie"),
]:
    result = select(route, permission)
    assert result == expected
    print(route, permission, "→", result)
