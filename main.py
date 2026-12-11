from math import isqrt


def read_integer():
    while True:
        raw = input("Введите целое число: ").strip()
        try:
            return int(raw)
        except ValueError:
            print("Предупреждение: введите целое число, например 17 или -8.")


def is_prime(number):
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    for divisor in range(3, isqrt(number) + 1, 2):
        if number % divisor == 0:
            return False
    return True


def yes_no(value):
    return "да" if value else "нет"


def analyze(number):
    print(f"Ваше число: {number}")
    if number > 0:
        print("Знак: положительное")
    elif number < 0:
        print("Знак: отрицательное")
    else:
        print("Знак: ноль")
    print(f"Чётное: {yes_no(number % 2 == 0)}")
    print(f"Нечётное: {yes_no(number % 2 != 0)}")
    print(f"Делится на 3: {yes_no(number % 3 == 0)}")
    print(f"Делится на 5: {yes_no(number % 5 == 0)}")
    print(f"Простое: {yes_no(is_prime(number))}")
    print(f"Количество цифр: {len(str(abs(number)))}")
    print(f"Полный квадрат: {yes_no(number >= 0 and isqrt(number) ** 2 == number)}")


def ask_continue():
    while True:
        answer = input("Проверить ещё одно число? (да/нет): ").strip().lower()
        if answer == "да":
            return True
        if answer == "нет":
            return False
        print("Предупреждение: введите «да» или «нет».")


def main():
    while True:
        analyze(read_integer())
        if not ask_continue():
            print("Работа программы завершена.")
            break
        print()


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nВвод завершён. Программа закрыта.")
