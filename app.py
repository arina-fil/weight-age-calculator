import customtkinter as ctk
from calc import (
    calculate,
    find_lightest,
    find_heaviest,
    find_closest
)

def on_click ():
    mass_txt = mass_entry.get().strip()
    age_txt = age_entry.get().strip()

    if mass_txt == "" or age_txt == "":
        result_label.configure(text = "Введите данные", text_color = "red")
        return

    try:
        mass = float(mass_txt.replace(",", "."))
        age = float(age_txt.replace(",", "."))
    except ValueError:
        result_label.configure(text="Нужно ввести число", text_color="red")
        return

    if mass <= 0 or age <= 0:
        result_label.configure(text="Вес и возраст должны быть положительные (больше 0)", text_color="red")
        return


    result = calculate(mass, age)
    lightest = find_lightest(result)
    heaviest = find_heaviest(result)
    closest = find_closest(result, mass)

    result_label.configure(
    text=f"Самый маленький вес: {lightest['name']}, {round(lightest['mass'], 2)} кг\n"
         f"Самый большой вес: {heaviest['name']}, {round(heaviest['mass'], 2)} кг\n"
         f"Ближе всего к земному: {closest['name']}, {round(closest['mass'], 2)} кг\n",
    text_color="green",)



app = ctk.CTk()
app.title("Калькулятор веса/возраста на планетах")
app.geometry("500x600")

mass_entry = ctk.CTkEntry(app, placeholder_text = "Вес в кг")
age_entry = ctk.CTkEntry(app, placeholder_text = "Возраст в годах")
mass_entry.pack(pady = 10)
age_entry.pack(pady = 10)

button = ctk.CTkButton(app, text = "Перевод", command = on_click)
button.pack(pady = 10)

result_label = ctk.CTkLabel(app, text="", font=("Calibri", 20), justify="left", wraplength=450,)
result_label.pack(pady = 10)

app.mainloop()
