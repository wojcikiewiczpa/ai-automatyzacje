"""Proste drzewo wyboru trybu pracy na fikcyjnych wymaganiach."""


def choose(*, continuous=False, tools=False, repeatable=False):
    if continuous:
        return "usługa z nadzorem"
    if tools:
        return "agent z ograniczonym dostępem"
    if repeatable:
        return "przepływ reguł w n8n"
    return "rozmowa z modelem"


cases = [
    ("Pomysł na notatkę", {}),
    ("Obsługa załączników", {"repeatable": True}),
    ("Analiza folderu dokumentów", {"tools": True}),
    ("Kolejka zdarzeń przez całą dobę", {"continuous": True}),
]
assert len({choose(**args) for _, args in cases}) == 4
for task, config in cases:
    print(task, "→", choose(**config))
