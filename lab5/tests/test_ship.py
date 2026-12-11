from ship import new_state, low_energy, spend_energy, describe, modules_upper


def test_low_energy():
    assert low_energy(new_state()["modules"]) == ["reactor", "airlock"]


def test_spend_energy():
    state = new_state()
    assert spend_energy(state, "reactor", 10) == 50
    assert state["reactor_charge"] == 50


def test_describe(capsys):
    describe(new_state())
    assert "Вы на мостике корабля" in capsys.readouterr().out


def test_modules_upper():
    assert modules_upper() == ["BRIDGE", "MESS", "REACTOR", "CARGO", "AIRLOCK", "CAPSULE"]
