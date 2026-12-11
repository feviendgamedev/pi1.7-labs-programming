import json
import pytest
from ship import new_state
from storage import save_game, load_game


@pytest.mark.parametrize("charge", [0, 25, 50, 100])
@pytest.mark.parametrize("systems", [
    [["reactor", False], ["oxygen", True]],
    [["reactor", True], ["navigation", False]],
])
def test_save_load(tmp_path, charge, systems):
    path = tmp_path / "aurora_save.json"
    state = new_state()
    state.update(room="reactor", reactor_charge=charge, systems=systems,
                 inventory=["tool"], visited=["bridge", "mess", "reactor"])
    state["modules"]["reactor"] = charge
    save_game(state, path)
    assert json.loads(path.read_text(encoding="utf-8")) == state
    assert load_game(path) == state


def test_invalid_json(tmp_path):
    path = tmp_path / "aurora_save.json"
    path.write_text("{invalid", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        load_game(path)


@pytest.mark.parametrize("key", ["room", "reactor_charge", "inventory", "systems", "modules", "visited"])
def test_missing_fields(tmp_path, key):
    path = tmp_path / "aurora_save.json"
    state = new_state()
    del state[key]
    path.write_text(json.dumps(state), encoding="utf-8")
    with pytest.raises(ValueError):
        load_game(path)
