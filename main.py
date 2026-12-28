planets = {
    "Sun": {"g": 273.99, "year": None},
    "Mercury": {"g": 3.70, "year": 87.97},
    "Venus": {"g": 8.87, "year": 224.7},
    "Moon": {"g": 1.62, "year": None},
    "Mars": {"g": 3.71, "year": 686.98},
    "Jupiter": {"g": 24.79, "year": 4332.59},
    "Saturn": {"g": 10.44, "year": 10759.22},
    "Uranus": {"g": 8.87, "year": 30685.4},
    "Neptune": {"g": 11.15, "year": 60189},
    "Pluto": {"g": 0.62, "year": 90560},
    "Io": {"g": 1.80, "year": None},
    "Europa": {"g": 1.31, "year": None},
    "Ganymede": {"g": 1.43, "year": None},
    "Callisto": {"g": 1.24, "year": None},
}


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

def calculate (mass, age):
    for name, data in planets.items():
        planet_mass = mass * data["g"] / 9.81
        if data["year"] is not None:
            planet_age = age * 365.25 / data["year"]
            print (f"{name} - вес: {round(planet_mass,2)}, возраст: {round(planet_age, 2)}")
        else:
            print (f"{name} - вес: {round(planet_mass,2)}, возраст посчитать невозможно")

calculate(mass, age)
