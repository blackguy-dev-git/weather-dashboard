import requests
import tkinter as tk

window = tk.Tk()

window.geometry("400x300")
window.config(bg="lightblue")
titel = "WeatherApp"


window.title(titel)



url = "c57b49fe0e44feb3bf8e8d485e6d90c6"
params = {
    "q" : "lahore",
    "appid" : "c57b49fe0e44feb3bf8e8d485e6d90c6",
    "units" : "metric"
}
url = "https://api.openweathermap.org/data/2.5/weather"
response = requests.get(url,params=params,timeout=10)
if response.status_code == 200:
    data = response.json()
    temp = data['main']['temp']
    feels = data['main']['feels_like']

    label = tk.Label(window, bg="blue", fg="white", text=f"Temperature = {temp}°C")
    label2 = tk.Label(window,bg="blue",fg="white",text=f"FeelsLike{feels}")
    label.pack(pady=20)
    label2.pack(pady=25)

else:
    print(f"Error {response.status_code}: {response.json()}")
window.mainloop()

