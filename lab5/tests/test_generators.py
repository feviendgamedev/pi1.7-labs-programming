import pytest
from generators import working_systems, broken_systems, applicable_items, reactor_messages


@pytest.mark.parametrize("systems, expected_on, expected_off", [
    ([["reactor", True], ["oxygen", False]], ["reactor"], ["oxygen"]),
    ([["reactor", True]], ["reactor"], []),
    ([["reactor", False]], [], ["reactor"]),
    ([], [], []),
])
def test_systems(systems, expected_on, expected_off):
    assert working_systems(systems) == expected_on
    assert broken_systems(systems) == expected_off


@pytest.mark.parametrize("inventory, room, fixed, expected", [
    (["tool"], "reactor", False, ["tool"]),
    (["tool"], "mess", False, []),
    ([], "reactor", False, []),
    (["tool"], "reactor", True, []),
    (["food"], "reactor", False, []),
])
def test_applicable_items(inventory, room, fixed, expected):
    assert applicable_items(inventory, room, [["reactor", fixed]]) == expected


@pytest.mark.parametrize("levels, expected", [
    ([0, 25, 49, 50, 100], ["Заряд: 0%", "Заряд: 25%", "Заряд: 49%"]),
    ([50, 80, 100], []),
    ([], []),
])
def test_reactor_messages(levels, expected):
    assert reactor_messages(levels) == expected
