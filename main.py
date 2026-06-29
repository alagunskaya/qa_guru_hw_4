import os


def welcome_user(name):
    """Функция для вывода приветствия."""
    return f"Привет, {name}! Добро пожаловать в программу."


def calculate_square(number):
    """Функция для вычисления квадрата числа."""
    return number ** 2


def main():
    """Основная логика программы."""
    print("--- Запуск главного скрипта main.py ---")

    # Пример 1: Работа с текстом
    user_name = os.getlogin()  # Получаем имя пользователя в системе Windows/Linux
    greeting = welcome_user(user_name)
    print(greeting)

    # Пример 2: Математическое вычисление с обработкой ошибок
    try:
        num = 5
        result = calculate_square(num)
        print(f"Квадрат числа {num} равен: {result}")
    except Exception as e:
        print(f"Произошла ошибка при вычислениях: {e}")

    print("--- Программа успешно завершила работу ---")


# Главная точка входа в программу
if __name__ == "__main__":
    main()