from ship import move, spend_energy, random_event, low_energy, modules_upper, describe
from generators import working_systems, broken_systems, applicable_items, reactor_messages
from storage import save_game, load_game


def show_help():
    commands = {"help": "список команд", "look": "осмотреть комнату",
                "go": "перейти в другую комнату", "take": "взять предмет",
                "use": "использовать предмет", "inventory": "инвентарь",
                "status": "состояние корабля", "visited": "посещённые модули",
                "low": "модули с низкой энергией", "modules": "названия модулей",
                "available": "применимые предметы", "save": "сохранить игру",
                "load": "загрузить игру", "exit": "выйти"}
    for command, description in commands.items():
        print(command, "-", description)


def take_item(state):
    item = input("Что взять? ").strip().lower()
    if state["room"] == "mess" and item == "tool":
        if item not in state["inventory"]:
            state["inventory"].append(item)
            print("Вы взяли ремонтный инструмент")
        else:
            print("Инструмент уже у вас")
    else:
        print("Здесь нет такого предмета")


def use_item(state):
    item = input("Что использовать? ").strip().lower()
    if item in applicable_items(state["inventory"], state["room"], state["systems"]):
        for pair in state["systems"]:
            if pair[0] == "reactor":
                pair[1] = True
        print("Вы успешно починили реактор!")
    else:
        print("Этот предмет сейчас нельзя использовать")


def go(state):
    room = move(state["room"], input("Куда перейти? ").strip().lower())
    if room == state["room"]:
        return
    state["room"] = room
    if room not in state["visited"]:
        state["visited"].append(room)
    spend_energy(state, room)
    print("Вы перешли в отсек:", room)
    if state["modules"][room] <= 0:
        return
    event = random_event()
    if event == 1:
        print("Утечка кислорода! Потеряно 10 единиц энергии")
        spend_energy(state, room, 10)
    elif event == 2:
        print("Сигнализация! Потеряно 5 единиц энергии")
        spend_energy(state, room, 5)
    elif event == 3:
        print("Найден ремонтный комплект!")
        if "tool" not in state["inventory"]:
            state["inventory"].append("tool")


def show_status(state):
    for module, energy in state["modules"].items():
        print(module, "-", energy)
    print("Заряд реактора:", state["reactor_charge"], "%")
    print("Работающие системы:", ", ".join(working_systems(state["systems"])) or "нет")
    print("Неработающие системы:", ", ".join(broken_systems(state["systems"])) or "нет")
    for message in reactor_messages([state["reactor_charge"]]):
        print("Внимание!", message)


def handle_command(command, state):
    if command == "help":
        show_help()
    elif command == "look":
        describe(state)
        if state["room"] == "reactor":
            print("Реактор отремонтирован" if "reactor" in working_systems(state["systems"])
                  else "Реактор повреждён. Нужен инструмент")
    elif command == "go":
        go(state)
    elif command == "take":
        take_item(state)
    elif command == "use":
        use_item(state)
    elif command == "inventory":
        print("Инвентарь:", ", ".join(state["inventory"]) or "пуст")
    elif command == "status":
        show_status(state)
    elif command == "visited":
        print(", ".join(sorted(set(state["visited"]))))
    elif command == "low":
        print(low_energy(state["modules"]))
    elif command == "modules":
        print(modules_upper())
    elif command == "available":
        print("Применимые предметы:", applicable_items(state["inventory"], state["room"], state["systems"]))
    elif command == "save":
        try:
            save_game(state)
            print("Игра сохранена")
        except (OSError, ValueError) as error:
            print("Ошибка сохранения:", error)
    elif command == "load":
        try:
            state = load_game()
            print("Игра загружена")
        except (OSError, ValueError) as error:
            print("Ошибка загрузки:", error)
    else:
        print("Неизвестная команда. Введите help")
    return state
