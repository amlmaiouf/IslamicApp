import tkinter as tk
from tkinter import ttk
import requests
import random
from hijri_converter import convert
from datetime import datetime

# ------------ FETCH PRAYER TIMES ---------------
def get_prayer_times(city, country):
    try:
        url = f"http://api.aladhan.com/v1/timingsByCity?city={city}&country={country}&method=2"
        response = requests.get(url).json()

        data = response["data"]["timings"]
        return data
    except:
        return None

# ------------ RANDOM AYAH ---------------------
def get_random_ayah():
    ayah_num = random.randint(1, 6236)
    url = f"http://api.alquran.cloud/v1/ayah/{ayah_num}/en.asad"
    response = requests.get(url).json()

    if response["status"] == "OK":
        ayah = response["data"]["text"]
        surah = response["data"]["surah"]["name"]
        return f"{ayah}\n\n— Surah {surah}"
    return "Failed to load Ayah."

# ------------ HIJRI DATE ----------------------
def get_hijri_date():
    today = datetime.now()
    hijri = convert.Gregorian(today.year, today.month, today.day).to_hijri()
    return f"{hijri.day} {hijri.month_name()} {hijri.year} AH"

# ------------ GUI ------------------------------
root = tk.Tk()
root.title("Islamic Desktop App")
root.geometry("500x600")
root.configure(bg="#1c1c1c")

title = tk.Label(root, text="﷽  Islamic Desktop App", font=("Arial", 20, "bold"), fg="white", bg="#1c1c1c")
title.pack(pady=10)

# CITY INPUT
city_label = tk.Label(root, text="City:", fg="white", bg="#1c1c1c")
city_label.pack()
city_entry = tk.Entry(root)
city_entry.pack()

country_label = tk.Label(root, text="Country:", fg="white", bg="#1c1c1c")
country_label.pack()
country_entry = tk.Entry(root)
country_entry.pack()

output_box = tk.Text(root, height=20, width=55, bg="#222", fg="white")
output_box.pack(pady=10)

def load_data():
    city = city_entry.get()
    country = country_entry.get()

    output_box.delete("1.0", tk.END)

    prayers = get_prayer_times(city, country)
    if prayers:
        output_box.insert(tk.END, "🕌 Prayer Times:\n")
        for p, t in prayers.items():
            output_box.insert(tk.END, f"{p}: {t}\n")
    else:
        output_box.insert(tk.END, "Failed to fetch prayer times.\n")

    output_box.insert(tk.END, "\n📖 Random Quran Ayah:\n")
    output_box.insert(tk.END, get_random_ayah())

    output_box.insert(tk.END, "\n\n🗓 Hijri Date:\n")
    output_box.insert(tk.END, get_hijri_date())

btn = tk.Button(root, text="Load Islamic Info", command=load_data, bg="#009670", fg="white", width=20)
btn.pack(pady=10)

root.mainloop()
