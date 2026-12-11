import random

modules = {"bridge": 100, "mess": 80, "reactor": 60,
           "cargo": 75, "airlock": 50, "capsule": 90}
transitions = {"bridge": ["mess"], "mess": ["bridge", "reactor", "cargo"],
               "reactor": ["mess"], "cargo": ["mess", "airlock"],
               "airlock": ["cargo", "capsule"], "capsule": ["airlock"]}
descriptions = {"bridge": "Вы на мостике корабля",
                "mess": "Вы в кают-компании. Здесь есть ремонтный инструмент",
                "reactor": "Вы в реакторном отсеке",
                "cargo": "Вы в грузовом трюме",
                "airlock": "Вы в шлюзе",
                "capsule": "Вы внутри спасательной капсулы"}


def new_state():
    return {"room": "bridge", "reactor_charge": modules["reactor"],
            "inventory": [], "systems": [["reactor", False],
            ["oxygen", True], ["navigation", True]],
            "modules": modules.copy(), "visited": ["bridge"]}


def low_energy(modules, threshold=70):
    return [m for m, e in modules.items() if e < threshold]


def modules_upper():
    return [m.upper() for m in modules]


def describe(state):
    room = state["room"]
    print(descriptions[room])
    print("Энергия модуля:", state["modules"][room])
    print("Переходы:", ", ".join(transitions[room]))


def move(room, direction):
    if direction == room:
        print("Вы уже находитесь здесь")
    elif direction in transitions[room]:
        return direction
    else:
        print("Нельзя перейти в эту комнату!")
    return room


def spend_energy(state, room, energy=5):
    state["modules"][room] = max(0, state["modules"][room] - energy)
    state["reactor_charge"] = state["modules"]["reactor"]
    return state["modules"][room]


def random_event():
    return random.randint(1, 10)
