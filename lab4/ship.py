import random


modules = {
    "bridge": 100,
    "mess": 80,
    "reactor": 60,
    "cargo": 75,
    "airlock": 50,
    "capsule": 90
}

transitions = {
    "bridge": ["mess"],
    "mess": ["bridge", "reactor", "cargo"],
    "reactor": ["mess"],
    "cargo": ["mess", "airlock"],
    "airlock": ["cargo", "capsule"],
    "capsule": ["airlock"]
}

descriptions = {
    "bridge": "Вы на мостике корабля",
    "mess": "Вы в кают-компании\n"
            "Здесь можно найти ремонтный инструмент",
    "reactor": "Вы в реакторном отсеке",
    "cargo": "Вы в грузовом трюме\n"
             "Здесь находятся контейнеры с грузом",
    "airlock": "Вы в шлюзе",
    "capsule": "Вы внутри спасательной капсулы"
}


def low_energy(modules, threshold=70):
    return [m for m, e in modules.items() if e < threshold]


def modules_upper():
    return [m.upper() for m in modules]


def describe(room):
    if room in descriptions:
        print(descriptions[room])
        print("Энергия модуля:", modules[room])
        print("Переходы:", ", ".join(transitions[room]))
    else:
        print("Неизвестный модуль")


def move(room, direction):
    if direction == room:
        print("Вы уже находитесь здесь")
        return room

    if direction in transitions[room]:
        return direction

    print("Нельзя перейти в эту комнату!")
    return room


def spend_energy(room, energy=5):
    modules[room] = max(0, modules[room] - energy)
    return modules[room]


def random_event():
    return random.randint(1, 10)
