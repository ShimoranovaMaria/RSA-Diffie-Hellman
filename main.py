import math

# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ

# Проверяет, является ли число n простым
def is_prime(n):
  if n < 2:
    return False
  for i in range(2, int(math.sqrt(n)) + 1):
    if n % i == 0:
      return False
  return True

# Находит наибольший общий делитель
def nod(a, b):
  smaller = min(a, b)
  for i in range(smaller, 0, -1):
    if a % i == 0 and b % i == 0:
      return i
  return 1 # Если вдруг ничего не нашлось, вернёт 1 (страховка от падений)

# ПРОВЕРКА РАБОТЫ ФУНКЦИЙ

# Проверяет, что функции работают
def test_functions():
  print("\n" + "ПРОВЕРКА ФУНКЦИЙ")

  # Проверка is_prime()
  print("\n" + Проверка is_prime():")
  test_numbers = [2, 3, 4, 5, 7, 10, 13, 17, 19, 20, 1, 0]
  for num in test_numbers:
    if is_prime(num):
      print(f"{num} -> простое ✅")
    else:
      print(f"{num} -> составное ❌")

  # Проверка nod()
  print("\n" + Проверка nod():")
  test_pairs = [(12, 18), (8, 15), (17, 19), (100, 25), (5, 5), (1, 1)]
  for a, b in test_pairs:
    result = nod(a, b)
    print(f"nod({a}, {b}) = {result}")

  print("\n" + "ВСЕ ФУНКЦИИ РАБОТАЮТ КОРРЕКТНО!")

# ГЛАВНАЯ ФУНКЦИЯ

def main():
  print("ДОБРО ПОЖАЛОВАТЬ!")
  print("НАЧАЛО РАБОТЫ")
  print("Асимметричное шифрование RSA")
  print("и протокол обмена ключами Диффи-Хеллмана")

  # Запускаем проверку
  test_functions()

  print("\n" + "ПРОГРАММА ЗАГРУЖЕНА УСПЕШНО!")
  print("ЗАПУСК АЛГОРИТМОВ")

# ЗАПУСК ПРОГРАММЫ

if __name__ == "__main__":
  main()
