#!/usr/bin/env python3
"""
Тестовый файл для ветки feature-test
Простая программа на Python
"""

def main():
    print("Добро пожаловать в ветку feature-test!")
    print("Это тестовый Python-скрипт.")
    
    # Пример работы с данными
    numbers = [1, 2, 3, 4, 5]
    total = sum(numbers)
    
    print(f"Сумма чисел {numbers} равна: {total}")
    print(f"Среднее значение: {total / len(numbers)}")
    
    # Проверка условий
    if total > 10:
        print("Сумма больше 10")
    else:
        print("Сумма 10 или меньше")

if __name__ == "__main__":
    main()
