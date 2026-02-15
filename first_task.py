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


def get_days_from_today(date_str: str) -> int:
    try:
        input_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Неправильний формат! Використовуйте YYYY-MM-DD.")

    today = datetime.today().date()
    delta_date = (input_date - today).days
    return delta_date

while True:
    date_str = input("Введіть дату у форматі YYYY-MM-DD (або 'exit' для виходу): ")

    # Перевірка на вихід
    if date_str.lower() == "exit":
        print("Програму завершено.")
        break

    try:
        days = get_days_from_today(date_str)
    except ValueError as e:
        print(e)
        continue

    if days > 0:
        print(f"До події залишилось: {days} {day_word_form(days)}.")
    elif days == 0:
        print("Упс, здається хтось забув, це ж сьогодні!")
    else:
        print(f"Від дня події минуло: {abs(days)} {day_word_form(days)}.")