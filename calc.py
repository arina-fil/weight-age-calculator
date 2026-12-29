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



def calculate (mass, age):
    result = []
    for name, data in planets.items():
        planet_mass = mass * data["g"] / 9.81
        percent = (planet_mass / mass - 1) * 100

        if percent > 0:
            arrow = "↑"
        else:
            arrow = "↓"
        
        if data["year"] is not None:
            planet_age = age * 365.25 / data["year"]
        else:
            planet_age = None

        result.append({"name": name, "mass": planet_mass, "percent": percent, "age": planet_age, "arrow": arrow})

    return result

def find_lightest (result):
    lightest = min(result, key=lambda item: abs(item["age"]))
    return lightest

def find_heaviest (result): 
    heaviest = max(result, key=lambda item: abs(item["mass"]))
    return heaviest

def find_closest (result, mass):
    closest = min(result, key=lambda item: abs(item["mass"] - mass))
    return closest
