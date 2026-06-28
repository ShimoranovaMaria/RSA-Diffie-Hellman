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

# ГЛАВНАЯ ФУНКЦИЯ

def main():
    while True:
        print("ДОБРО ПОЖАЛОВАТЬ!")
        print("ВЫБЕРИТЕ АЛГОРИТМ:")
        print("1 - RSA")
        print("2 - Диффи-Хеллман")
        print("3 - Выход")

        choice = input("ВАШ ВЫБОР (1-3): ")

        if choice == "1":
            # RSA
      
            print("\nRSA")
        
            # Ввод p и q
            p = int(input("Введите простое число p:"))
            while not is_prime(p):
                print("Ошибка: p должно быть простым!")
                p = int(input("Введите p:"))
        
            q = int(input("Введите простое число q:"))
            while not is_prime(q):
                print("Ошибка: q должно быть простым!")
                q = int(input("Введите q:"))
          
            # Вычисление
            n = p * q
            phi = (p - 1) * (q - 1)
            print(f"\n" + "n = {n}, φ(n) = {phi}")
        
            # Выбор e
            e = 2
            while nod(e, phi) != 1:
                e += 1
            print(f"e = {e}")
        
            # Поиск d
            d = 1
            while (d * e) % phi != 1:
                d += 1
            print(f"d = {d}")
    
            print("\nРезультат:")
            print("n =", n)
            print("phi =", phi)
            print("e =", e)
            print("d =", d)
            print(f"Открытый ключ: {{{e}, {n}}}")
            print(f"Закрытый ключ: {{{d}, {n}}}")
        
            # Шифрование
            M = int(input("\n" + "Введите сообщение M: "))
            C = (M ** e) % n
            print(f"Зашифровано: {M}^{e} mod {n} = {C}")
        
            # Расшифрование
            M2 = (C ** d) % n
            print(f"Расшифровано: {C}^{d} mod {n} = {M2}")
        
            if M == M2:
                print("\nУСПЕХ!")
            else:
                print("\nОШИБКА!")

        elif choice == "2":
            # ПРОТОКОЛ ДИФФИ-ХЕЛЛМАНА
    
            print("\nПРОТОКОЛ ДИФФИ-ХЕЛЛМАНА")
    
            p = int(input("Введите простое число p: "))
            while not is_prime(p):
                print("Ошибка: p должно быть простым!")
                p = int(input("Введите p: "))
    
            g = int(input("Введите число g (генератор): "))
    
            a = int(input("Введите секрет Алисы a: "))
            b = int(input("Введите секрет Боба b: "))
    
            A = (g ** a) % p
            B = (g ** b) % p
            print(f"\nАлиса отправляет: A = {A}")
            print(f"Боб отправляет: B = {B}")
    
            K_alice = (B ** a) % p
            K_bob = (A ** b) % p
            print(f"\nОбщий секрет Алисы: K = {K_alice}")
            print(f"Общий секрет Боба: K = {K_bob}")
    
            if K_alice == K_bob:
                print(f"\nОбщий секретный ключ: K = {K_alice}")
            else:
                print("\nОшибка! Ключи не совпадают!")
        elif choice == "3":
            print("\nДО СВИДАНИЯ!")
            break
        else:
            print("НЕВЕРНЫЙ ВЫБОР!")

# ЗАПУСК ПРОГРАММЫ

if __name__ == "__main__":
    main()
