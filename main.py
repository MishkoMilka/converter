usd_to_uah = 43.24
eur_to_uah = 50.33
usd_to_eur = 0.86  

print("Оберіть напрямок конвертації:")
print("1. USD -> UAH (Долари в гривні)")
print("2. USD -> EUR (Долари в євро)")
print("3. UAH -> USD (Гривні в долари)")
print("4. UAH -> EUR (Гривні в євро)")

choice = input("Введіть номер операції (1-4): ")
amount = float(input("Введіть суму для конвертації: "))

if choice == '1':
    result = amount * usd_to_uah
    print(f"Результат: {result:.2f} UAH")
elif choice == '2':
    result = amount * usd_to_eur
    print(f"Результат: {result:.2f} EUR")
elif choice == '3':
    result = amount / usd_to_uah
    print(f"Результат: {result:.2f} USD")
elif choice == '4':
    result = amount / eur_to_uah
    print(f"Результат: {result:.2f} EUR")
else:
    print("Помилка: невірний вибір операції.")