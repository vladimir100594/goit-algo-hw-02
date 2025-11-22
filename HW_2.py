from collections import deque


def is_palindrome(input_string):
    """
    Перевіряє, чи є рядок паліндромом, використовуючи deque.
    
    Функція нечутлива до регістру та пробілів.
    
    Args:
        input_string (str): Рядок для перевірки
        
    Returns:
        bool: True, якщо рядок є паліндромом, False - інакше
    """
    # Очищаємо рядок від пробілів та приводимо до нижнього регістру
    cleaned_string = ''.join(input_string.split()).lower()
    
    # Створюємо deque з символів очищеного рядка
    char_deque = deque(cleaned_string)
    
    # Порівнюємо символи з обох кінців черги
    while len(char_deque) > 1:
        # Витягуємо символи з обох кінців
        first_char = char_deque.popleft()
        last_char = char_deque.pop()
        
        # Якщо символи не збігаються, це не паліндром
        if first_char != last_char:
            return False
    
    # Якщо всі символи збіглися, це паліндром
    return True


# Тестування функції
if __name__ == "__main__":
    # Тестові рядки
    test_strings = [
        "радар",
        "А роза упала на лапу Азора",
        "Козак",
        "Не паліндром",
        "Я несу гусеня",
        "abc",
        "abba",
        "Level",
        "Madam",
        "A man a plan a canal Panama"
    ]
    
    print("Перевірка паліндромів:\n")
    for test_string in test_strings:
        result = is_palindrome(test_string)
        print(f"'{test_string}' - {'Паліндром ✓' if result else 'Не паліндром ✗'}")
