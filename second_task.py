import random


def get_numbers_ticket(min: int, max: int, quantity: int) -> list:
    # Генерує набір унікальних випадкових чисел для лотерейного квитка.
    if min < 1 or max > 1000 or quantity > (max - min + 1) or min > max:
        return []

    numbers = random.sample(range(min, max + 1), quantity)
    return sorted(numbers)


def lottery_program():

    # Основна програма: запитує 6 чисел користувача, генерує випадкові числа та порівнює результати.

    while True:
        user_input = input("Введіть 6 чисел через пробіл (або 'exit' для виходу): ")

        if user_input.lower() == "exit":
            print("Програму завершено.")
            break

        try:
            # Перетворюємо введені числа у список
            user_numbers = list(map(int, user_input.split()))

            if len(user_numbers) != 6:
                print("Треба ввести рівно 6 чисел!")
                continue

            # Генеруємо випадкові числа
            lottery_numbers = get_numbers_ticket(1, 49, 6)

            # Порівнюємо
            matches = set(user_numbers) & set(lottery_numbers)

            print("Ваші числа:", sorted(user_numbers))
            print("Випали числа:", lottery_numbers)
            print(f"Співпало {len(matches)} чисел:", sorted(matches) if matches else "немає збігів")

        except ValueError:
            print("Неправильний формат! Введіть 6 чисел через пробіл.")

# виклик функції
lottery_program()