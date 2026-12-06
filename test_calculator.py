import pytest
from calculator import addieren, subtrahieren


def test_addieren():
    # Standard- und Rand-Tests
    assert addieren(2, 2) == 4
    assert addieren(0, 0) == 0
    assert addieren(-15, -15) == -30

    # Fehler-Tests (prüfen, ob bei falschen Datentypen ein TypeError geworfen wird)
    with pytest.raises(TypeError):
        addieren("4", 4)

    # TODO (Aufgabe 3): Schreibe einen weiteren Fehler-Test für addieren(None, 5)


def test_subtrahieren():
    assert subtrahieren(2, 2) == 0

    # TODO (Aufgabe 3): Ergänze zwei Rand-Tests für subtrahieren:
    # 1. Zwei Nullen (0, 0) sollen 0 ergeben
    # 2. Zwei negative Zahlen (-15, -15) sollen 0 ergeben

    with pytest.raises(TypeError):
        subtrahieren("4", 4)
    with pytest.raises(TypeError):
        subtrahieren(None, 5)