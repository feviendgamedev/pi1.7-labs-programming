import random
from ship import new_state
from commands import handle_command
from generators import working_systems


def main():
    random.seed(42)
    state = new_state()
    print("=== Космический корабль «Аврора» ===")
    print("Почините реактор и запустите спасательную капсулу!")
    print("Введите help, чтобы увидеть команды")
    while True:
        room = state["room"]
        print("\nТекущая комната:", room)
        print("Энергия модуля:", state["modules"][room])
        if state["modules"][room] <= 0:
            print("Энергия модуля закончилась! Вы проиграли")
            break
        if room == "capsule" and "reactor" in working_systems(state["systems"]):
            print("Спасательная капсула успешно запущена! Победа!")
            break
        command = input("Введите команду: ").strip().lower()
        if command == "exit":
            print("Вы завершили игру")
            break
        state = handle_command(command, state)


if __name__ == "__main__":
    main()
