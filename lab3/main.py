import random
from ship import describe, move, spend_energy, random_event

random.seed(42)


def show_help():
    print("Доступные команды:")
    print("help - список команд")
    print("look - осмотреть комнату")
    print("go - перейти в другую комнату")
    print("take - взять предмет")
    print("use - использовать предмет")
    print("inventory - проверить инвентарь")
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
    energy = 100
    reactor_fixed = False
    has_tool = False

    while True:
        print("\nТекущая комната:", room)
        print("Энергия:", energy, "\n")

        if energy <= 0:
            print("Энергия закончилась!")
            print("Корабль обесточен. Вы проиграли")
            break

        if room == "capsule" and reactor_fixed and energy > 0:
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
                energy = spend_energy(energy)
                print("Вы перешли в отсек:", room)

                if energy > 0:
                    event = random_event()

                    if event == 1:
                        print("Внимание! Утечка кислорода!")
                        print("Потеряно 10 единиц энергии")
                        energy = spend_energy(energy, 10)

                    elif event == 2:
                        print("Сработала сигнализация!")
                        print("Потеряно 5 единиц энергии")
                        energy = spend_energy(energy, 5)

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

        elif command == "exit":
            print("Вы завершили игру")
            break

        else:
            print("Неизвестная команда. Введите help")


if __name__ == "__main__":
    main()
