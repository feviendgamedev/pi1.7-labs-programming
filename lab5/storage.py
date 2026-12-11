import json
from ship import modules

SAVE_FILE = "aurora_save.json"


def validate_state(state):
    required = {"room", "reactor_charge", "inventory", "systems", "modules", "visited"}
    if not isinstance(state, dict) or not required.issubset(state):
        raise ValueError("Отсутствуют обязательные поля сохранения")
    if state["room"] not in modules:
        raise ValueError("Неизвестная комната")
    charge = state["reactor_charge"]
    if type(charge) is not int or not 0 <= charge <= 100:
        raise ValueError("Некорректный заряд реактора")
    inventory = state["inventory"]
    if not isinstance(inventory, list) or any(item != "tool" for item in inventory):
        raise ValueError("Некорректный инвентарь")
    systems = state["systems"]
    if not isinstance(systems, list) or any(
        not isinstance(pair, list) or len(pair) != 2
        or not isinstance(pair[0], str) or type(pair[1]) is not bool
        for pair in systems
    ):
        raise ValueError("Некорректный статус систем")
    names = [pair[0] for pair in systems]
    if "reactor" not in names or len(names) != len(set(names)):
        raise ValueError("Некорректный набор систем")
    energies = state["modules"]
    if (not isinstance(energies, dict) or energies.keys() != modules.keys()
            or any(type(e) is not int or not 0 <= e <= 100 for e in energies.values())
            or energies["reactor"] != charge):
        raise ValueError("Некорректная энергия модулей")
    visited = state["visited"]
    if (not isinstance(visited, list) or any(not isinstance(r, str) or r not in modules for r in visited)
            or state["room"] not in visited):
        raise ValueError("Некорректный список посещённых комнат")


def save_game(state, filename=SAVE_FILE):
    validate_state(state)
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(state, file, ensure_ascii=False, indent=4)


def load_game(filename=SAVE_FILE):
    with open(filename, "r", encoding="utf-8") as file:
        state = json.load(file)
    validate_state(state)
    return state
