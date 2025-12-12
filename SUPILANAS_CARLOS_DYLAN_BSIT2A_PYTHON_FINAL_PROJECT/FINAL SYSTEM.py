import tkinter as tk
from tkinter import ttk
from tkinter import PhotoImage


# ------------- CONVERSION FUNCTIONS --------------------
def convert_units():
    category = category_var.get()
    from_unit = from_var.get()
    to_unit = to_var.get()
    value_text = entry.get()

    if value_text.strip() == "":
        result_label.config(text="Please enter a value.", fg="red")
        return

    try:
        value = float(value_text)
    except:
        result_label.config(text="Invalid number format.", fg="red")
        return
# ----------- LENGTH CONVERSION --------------
    length_factors = {
        "Meters": 1,
        "Kilometers": 1000,
        "Centimeters": 0.01,
        "Millimeters": 0.001,
        "Miles": 1609.34,
        "Feet": 0.3048,
        "Inches": 0.0254
    }
# ------------ MASS CONVERSION -------------
    weight_factors = {
        "Grams": 1,
        "Kilograms": 1000,
        "Milligrams": 0.001,
        "Pounds": 453.592,
        "Ounces": 28.3495
    }
# ------------- AREA CONVERSION ---------------
    area_factors = {
        "Square Meters": 1,
        "Square Kilometers": 1000000,
        "Square Centimeters": 0.0001,
        "Square Millimeters": 0.000001,
        "Hectares": 10000,
        "Acres": 4046.86,
        "Square Feet": 0.092903,
        "Square Inches": 0.00064516
    }
# --------- CONVERT FROM to / TO EX(METERS TO CENTIMETERS) LENGTH ---------------
    if category == "Length":
        base = value * length_factors[from_unit]
        result = base / length_factors[to_unit]

# CONVERT FROM to/ TO EX (GRAMS TO KILOGRAMS)
    elif category == "Weight":
        base = value * weight_factors[from_unit]
        result = base / weight_factors[to_unit]

# CONVERT FROM to/ TO EX (SQUARE METERS TO SQUARE KILOMETERS)
    elif category == "Area":
        base = value * area_factors[from_unit]
        result = base / area_factors[to_unit]



# ---------------- TEMPERATURE CONVERSION -----------------
    elif category == "Temperature":
        if from_unit == "Celsius":
            if to_unit == "Fahrenheit":
                result = value * 9 / 5 + 32
            elif to_unit == "Kelvin":
                result = value + 273.15
            else:
                result = value

        elif from_unit == "Fahrenheit":
            if to_unit == "Celsius":
                result = (value - 32) * 5 / 9
            elif to_unit == "Kelvin":
                result = (value - 32) * 5 / 9 + 273.15
            else:
                result = value

        elif from_unit == "Kelvin":
            if to_unit == "Celsius":
                result = value - 273.15
            elif to_unit == "Fahrenheit":
                result = (value - 273.15) * 9 / 5 + 32
            else:
                result = value

    result_label.config(text=f"{result:.4f}", fg="#0044aa")

# -------------------- ENTRY DEF NUMBER LIMITER --------------------------
def limit_length(new_value):
    return len(new_value) <= 12



# ------ GUI SET UP -------------

window = tk.Tk()
window.title("ConvertX")
window.geometry("600x340")
window.resizable(False, False)

# ---------------- LOGO AND BACKGROUND PHOTO ----------------------
icon = PhotoImage(file="NEWLOGO (1).png")
window.iconphoto(True, icon)

image_path = PhotoImage(file="NEWLOGO (1).png")
bg_image = tk.Label(window, image=image_path)
bg_image.pack()

# MAIN CONTAINER FRAME (Card UI)
card = tk.Frame(window, bg="#95e2f5", bd=2, relief="ridge", )
card.place(relx=0.5, rely=0.5, anchor="center", width=420, height=260)

card = tk.Frame(window, bg="#f9fbff", width=480, height=260, bd=0, highlightthickness=0)
card.place(relx=0.5, rely=0.5, anchor="center")

# COMBOBOX STYLE COLOR
style = ttk.Style()
style.theme_use("clam")

style.configure("TCombobox",
                fieldbackground="#ffffff",
                background="#007acc",
                selectbackground="#cce6ff",
                foreground="#000000",
                bordercolor="#007acc",
                arrowsize=16)

style.map("TCombobox",
          fieldbackground=[("readonly", "#ffffff")],
          selectbackground=[("readonly", "black")])

# ---------- Widgets Inside Card --------------

title = tk.Label(card, text="CONVERT X", font=("Arial Black", 16), bg="#91a2ff", fg="#007acc")
title.pack(pady=5)

category_var = tk.StringVar()
from_var = tk.StringVar()
to_var = tk.StringVar()

# --------------- COMBOBOX FUNCTIONS AND COLORS ----------------

label_category = tk.Label(card, text="Category:", bg="white", fg="#2542fa", font=("Arial", 11))
label_category.pack()

category_menu = ttk.Combobox(card, textvariable=category_var, state="readonly",
                             values=["Length", "Weight", "Temperature", "Area"], width=22)
category_menu.pack(pady=3)

# ----------- ROW FROM COMBOBOX -----------------
row = tk.Frame(card, bg="white")
row.pack(pady=5)

tk.Label(row, text="From:", font=("Arial", 10), bg="white").grid(row=0, column=0, padx=5)
from_menu = ttk.Combobox(row, textvariable=from_var, state="readonly", width=15)
from_menu.grid(row=0, column=1, padx=5)

# ---------------- ROW TO COMBOBOX --------------
tk.Label(row, text="To:", font=("Arial", 10), bg="white").grid(row=0, column=2, padx=5)
to_menu = ttk.Combobox(row, textvariable=to_var, state="readonly", width=15)
to_menu.grid(row=0, column=3, padx=5)

# ----------- FUNCTIONS OF UNITS IN COMBOBOX -------------
def update_units(event):
    cat = category_var.get()
    if cat == "Length":
        u = ["Meters", "Kilometers", "Centimeters", "Millimeters", "Miles", "Feet", "Inches"]
    elif cat == "Weight":
        u = ["Grams", "Kilograms", "Milligrams", "Pounds", "Ounces"]
    elif cat == "Area":
        u = [
            "Square Meters", "Square Kilometers", "Square Centimeters",
            "Square Millimeters", "Hectares", "Acres",
            "Square Feet", "Square Inches"
        ]
    else:
        u = ["Celsius", "Fahrenheit", "Kelvin"]

    from_menu["values"] = u
    to_menu["values"] = u


category_menu.bind("<<ComboboxSelected>>", update_units)

# -------------- ENTRY NUMBER LIMITER -----------
vcmd = (window.register(limit_length), "%P")

tk.Label(card, text="Enter Value:", font=("Arial", 10), bg="white").pack()
entry = tk.Entry(card, width=30, font=("Arial", 10),
                 validate="key", validatecommand=vcmd)
entry.pack(pady=3)

# CONVERT BUTTON ------------------
convert_button = tk.Button(card, text="CONVERT", command=convert_units,
                           bg="#007acc", fg="white", width=15,
                           font=("Arial Black", 10), relief="raised", bd=3)
convert_button.pack(pady=8)

# CONVERSION RESULT
result_label = tk.Label(card, text="Result will appear here",
                        font=("Arial Black", 12), bg="#91a2ff", fg="#0044aa")
result_label.pack()

window.mainloop()