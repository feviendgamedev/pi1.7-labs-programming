from ship import (
    modules,
    low_energy,
    spend_energy,
    describe,
    modules_upper
)


def test_low_energy():
    test_modules = {
        "bridge": 100,
        "mess": 80,
        "reactor": 60,
        "cargo": 70,
        "airlock": 50
    }

    assert low_energy(test_modules, 70) == [
        "reactor", "airlock"
    ]

    assert low_energy(test_modules, 50) == []


def test_spend_energy(monkeypatch):
    monkeypatch.setitem(modules, "bridge", 100)

    assert spend_energy("bridge", 10) == 90
    assert modules["bridge"] == 90

    assert spend_energy("bridge") == 85
    assert spend_energy("bridge", 100) == 0


def test_describe(capsys):
    describe("bridge")

    result = capsys.readouterr()

    assert "Вы на мостике корабля" in result.out
    assert "Переходы: mess" in result.out
    assert "Энергия модуля:" in result.out


def test_modules_upper():
    assert modules_upper() == [
        "BRIDGE",
        "MESS",
        "REACTOR",
        "CARGO",
        "AIRLOCK",
        "CAPSULE"
    ]
