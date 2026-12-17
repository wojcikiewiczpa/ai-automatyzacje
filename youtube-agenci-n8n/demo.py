"""Przygotowanie kolejki bez pobierania danych z YouTube."""


def candidates(known, videos):
    seen = set(known)
    for video in videos:
        key = video["video_id"].strip()
        if key and key not in seen:
            seen.add(key)
            yield key


feed = [{"video_id": "film-A", "title": "Zmieniony tytuł"},
        {"video_id": "film-B", "title": "Agent lokalny"},
        {"video_id": "film-B", "title": "Agent lokalny w praktyce"},
        {"video_id": "film-C", "title": "Weryfikacja dokumentu"}]
queue = list(candidates({"film-A"}, feed))
assert queue == ["film-B", "film-C"]
assert not list(candidates({"film-A", *queue}, feed))
print("Do analizy:", queue)
