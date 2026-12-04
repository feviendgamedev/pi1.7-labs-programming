import random


def describe(room):
    if room == "bridge":
        print("Вы на мостике корабля")
        print("Переходы: mess")

    elif room == "mess":
        print("Вы в кают-компании")
        print("Здесь можно найти ремонтный инструмент")
        print("Переходы: bridge, reactor, cargo")

    elif room == "reactor":
        print("Вы в реакторном отсеке")
        print("Переходы: mess")

    elif room == "cargo":
        print("Вы в грузовом трюме")
        print("Здесь находятся контейнеры с грузом")
        print("Переходы: mess, airlock")

    elif room == "airlock":
        print("Вы в шлюзе")
        print("Переходы: cargo, capsule")

    elif room == "capsule":
        print("Вы внутри спасательной капсулы")
        print("Переходы: airlock")


def move(room, direction):
    if direction == room:
        print("Вы уже находитесь здесь")
        return room

    elif room == "bridge" and direction == "mess":
        return direction

    elif room == "mess" and direction == "bridge":
        return direction

    elif room == "mess" and direction == "reactor":
        return direction

    elif room == "reactor" and direction == "mess":
        return direction

    elif room == "mess" and direction == "cargo":
        return direction

    elif room == "cargo" and direction == "mess":
        return direction

    elif room == "cargo" and direction == "airlock":
        return direction

    elif room == "airlock" and direction == "cargo":
        return direction

    elif room == "airlock" and direction == "capsule":
        return direction

    elif room == "capsule" and direction == "airlock":
        return direction

    else:
        print("Нельзя перейти в эту комнату!")
        return room


def spend_energy(energy, amount=5):
    energy -= amount
    return energy


def random_event():
    event = random.randint(1, 10)
    return event
