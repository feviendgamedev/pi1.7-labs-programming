import random

from ship import (
    modules,
    describe,
    move,
    spend_energy,
    random_event,
    low_energy,
    modules_upper
)

random.seed(42)


def show_help():
    print("Доступные команды:")
    print("help - список команд")
    print("look - осмотреть комнату")
    print("go - перейти в другую комнату")
    print("take - взять предмет")
    print("use - использовать предмет")
    print("inventory - проверить инвентарь")
    print("status - энергия всех модулей")
    print("visited - посещённые модули")
    print("low - модули с низкой энергией")
    print("modules - названия всех модулей")
    print("exit - выйти из игры")


def take_item(room, has_tool):
    item = input("Что взять? ")

    if room == "mess" and item == "tool":
        if not has_tool:
            print("Вы взяли ремонтный инструмент")
            return True
        else:
            print("Инструмент уже у вас")
    else:
        print("Здесь нет такого предмета")

    return has_tool


def use_item(room, has_tool, reactor_fixed):
    item = input("Что использовать? ")

    if item == "tool":
        if not has_tool:
            print("У вас нет инструмента")

        elif room != "reactor":
            print("Инструмент нужно использовать в реакторе")

        elif reactor_fixed:
            print("Реактор уже отремонтирован")

        else:
            print("Вы успешно починили реактор!")
            return True
    else:
        print("Этот предмет нельзя использовать")

    return reactor_fixed


def show_inventory(has_tool):
    if has_tool:
        print("Инвентарь: tool")
    else:
        print("Инвентарь пуст")


def main():
    print("=== Космический корабль «Аврора» ===")
    print("Почините реактор и запустите спасательную капсулу!")
    print("Введите help, чтобы увидеть команды\n")

    room = "bridge"
    visited = {room}
    reactor_fixed = False
    has_tool = False

    while True:
        print("\nТекущая комната:", room)
        print("Энергия модуля:", modules[room], "\n")

        if modules[room] <= 0:
            print("Энергия модуля закончилась!")
            print("Вы проиграли")
            break

        if room == "capsule" and reactor_fixed:
            print("Спасательная капсула успешно запущена!")
            print("Вы спаслись! Победа!")
            break

        command = input("Введите команду: ")

        if command == "help":
            show_help()

        elif command == "look":
            describe(room)

            if room == "reactor":
                if reactor_fixed:
                    print("Реактор уже отремонтирован")
                else:
                    print("Реактор повреждён. Нужен инструмент")

        elif command == "go":
            direction = input("Куда перейти? ")
            new_room = move(room, direction)

            if new_room != room:
                room = new_room
                visited.add(room)
                spend_energy(room)

                print("Вы перешли в отсек:", room)

                if modules[room] > 0:
                    event = random_event()

                    if event == 1:
                        print("Внимание! Утечка кислорода!")
                        print("Потеряно 10 единиц энергии")
                        spend_energy(room, 10)

                    elif event == 2:
                        print("Сработала сигнализация!")
                        print("Потеряно 5 единиц энергии")
                        spend_energy(room, 5)

                    elif event == 3:
                        print("Найден ремонтный комплект!")

                        if not has_tool:
                            has_tool = True
                            print("Получен ремонтный инструмент")
                        else:
                            print("Инструмент уже у вас")

        elif command == "take":
            has_tool = take_item(room, has_tool)

        elif command == "use":
            reactor_fixed = use_item(
                room, has_tool, reactor_fixed
            )

        elif command == "inventory":
            show_inventory(has_tool)

        elif command == "status":
            print("Энергия модулей:")

            for m, e in modules.items():
                print(m, "-", e)

        elif command == "visited":
            print("Посещённые модули:")
            print(", ".join(sorted(visited)))

        elif command == "low":
            print("Модули с энергией ниже 70:")
            print(low_energy(modules, 70))

        elif command == "modules":
            print(modules_upper())

        elif command == "exit":
            print("Вы завершили игру")
            break

        else:
            print("Неизвестная команда. Введите help")


if __name__ == "__main__":
    main()
