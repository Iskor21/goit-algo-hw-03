from datetime import datetime


def day_word_form(n: int) -> str:
   # Повертає правильну форму слова 'день' залежно від числа.
    n = abs(n)
    if n % 10 == 1 and n % 100 != 11:
        return "день"
    elif n % 10 in [2, 3, 4] and not (12 <= n % 100 <= 14):
        return "дні"
    else:
        return "днів"


def get_days_from_today():
    while True:
        date_str = input("Введіть дату у форматі YYYY-MM-DD (або 'exit' для виходу): ")

        # Перевірка на вихід
        if date_str.lower() == "exit":
            print("Програму завершено.")
            break

        # Перевірка правильності формату
        try:
            input_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            print("Неправильний формат! Введіть дату у форматі YYYY-MM-DD.")
            continue  # повертаємось на новий цикл

        today = datetime.today().date()
        delta_date = (input_date - today).days

        # Вивід повідомлення згідно значення delta_date
        if input_date > today:
            n = abs(delta_date)
            print(f"До події залишилось: {n} {day_word_form(n)}.")
        elif input_date == today:
            print("Упс, здається хтось забув, це ж сьогодні!")
        else:
            n = abs(delta_date)
            print(f"Від дня події минуло: {n} {day_word_form(n)}.")


# Виклик функції
get_days_from_today()