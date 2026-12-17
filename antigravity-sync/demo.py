"""Model optymistycznej kontroli wersji bez odczytu sesji ani dysku."""
from hashlib import sha256


def version(data):
    return sha256(data.encode("utf-8")).hexdigest()


def propose(current, expected, content, checksum):
    if version(current) != expected:
        return current, "konflikt"
    if version(content) != checksum:
        return current, "błąd integralności"
    return content, "zapisano"


state = "wersja początkowa"
initial = version(state)
state, status = propose(state, initial, "zmiana B", version("zmiana B"))
assert status == "zapisano"
state, status = propose(state, initial, "zmiana A", version("zmiana A"))
assert state == "zmiana B" and status == "konflikt"
print(state, status)
assert propose(state, version(state), "zmiana A", "uszkodzone")[1] == "błąd integralności"
