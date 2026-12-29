import customtkinter as ctk

def on_click ():
    mass = float(mass_entry.get())
    age = int(age_entry.get())
    result_mass.configure(text = f"Введите вес: {mass} кг")
    result_age.configure(text = f"Введите возраст: {age}")

app = ctk.CTk()
app.title("Калькулятор веса/возраста на планетах")
app.geometry("500x600")

mass_entry = ctk.CTkEntry(app, placeholder_text = "Вес в кг")
age_entry = ctk.CTkEntry(app, placeholder_text = "Возраст в годах")
mass_entry.pack(pady = 10)
age_entry.pack(pady = 10)

button = ctk.CTkButton(app, text = "Перевод", command = on_click)
button.pack(pady = 10)

result_label = ctk.CTkLabel(app, text = "")
result_label.pack(pady = 10)

app.mainloop()
