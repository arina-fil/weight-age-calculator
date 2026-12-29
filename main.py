from calc import calculate, find_lightest, find_heaviest, find_closest


while True:
    mass_txt = input("Введите вес в кг: ").strip()
    age_txt = input("Введите возраст в годах: ").strip()
    if mass_txt == "" or age_txt == "":
        print("Вы ничего не ввели")
        continue
    try:
        mass = float(mass_txt) 
        age = int(age_txt)
        if mass > 0 and age > 0:
            break
        print ("Вес/возраст должен быть больше 0")
    except ValueError:
        print("Некорректный ввод. Пожалуйста, введите число.")

result = calculate(mass, age)
print()
for item in result:
    if item['age'] is not None:
        print(f"{item['name']}, вес: {round(item['mass'], 2)} на {abs(round(item['percent'], 2))}% {item['arrow']}, возраст: {round(item['age'], 2)}")
    else:
        print(f"{item['name']}, вес: {round(item['mass'], 2)} на {abs(round(item['percent'], 2))}% {item['arrow']}, возраст: посчитать невозможно")

lightest = find_lightest(result)
heaviest = find_heaviest(result)
closest = find_closest(result, mass)


print()
print(f"Самый легкий вес: {lightest['name']}, {round(lightest['mass'], 2)} кг")
print(f"Самый тяжелый вес: {heaviest['name']}, {round(heaviest['mass'], 2)} кг")
print(f"Ближе всего к земному: {closest['name']}, {round(closest['mass'], 2)} кг")

