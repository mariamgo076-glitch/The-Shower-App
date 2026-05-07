from tkinter import *
from tkinter import messagebox
import weather

def process_data():
    city=city_entry.get()
    email=email_entry.get()

    if "@" in email and email.endswith("gmail.com"):
        weather_result= weather.get_weather(city)

        messagebox.showinfo("WEATHER INFO",weather_result)
    
        weather.send_test_email(email, weather_result)
    else:
        messagebox.showerror("Error", "Not a valid Gmail address!")
    print(f"City: {city}")
    print(f"Email: {email}")

root=Tk()
root.title("WEATHER API_ Mariam")
root.geometry('500x400')
title_label = Label(root, text="Weather App", font=("Courier", 20))
title_label.pack(pady=10)
city_entry = Entry(root, width=30)
city_entry.pack(pady=5)
email_entry = Entry(root, width=30)
email_entry.pack(pady=5)


search_btn = Button(root, text="Get Weather", width=15 , command=process_data)
search_btn.pack(pady=20)

root.mainloop()