import tkinter as tk
import urllib.request
import time
import requests

def getWeather(event=None):
    city = textfield.get()
    api = "https://api.openweathermap.org/data/2.5/weather?q=" + city + "&appid=3265823da8818ce04834cf4f5fa98df6"
    response = requests.get(api)
    json_data = response.json()
    condition = json_data['weather'][0]['main']
    temp = int(json_data['main']['temp'] - 273.15)
    min_temp = int(json_data['main']['temp_min'] - 273.15)
    max_temp = int(json_data['main']['temp_max'] - 273.15)
    pressure = json_data['main']['pressure']
    humidity = json_data['main']['humidity']
    sunrise = time.strftime("%I:%M:%S", time.gmtime(json_data['sys']['sunrise'] - 21600))
    sunset = time.strftime("%I:%M:%S", time.gmtime(json_data['sys']['sunset'] - 21600))
    wind = json_data['wind']['speed']
    
    
    final_info = condition + "\n" + str(int(temp)) + "°C"
    final_data = "Min Temp: " + str(min_temp) + "°C\n" + "Max Temp: " + str(max_temp) + "°C\n" + "Pressure: " + str(pressure) + "\n" + "Humidity: " + str(humidity) + "\n" + "Sunrise: " + str(sunrise) + "\n" + "Sunset: " + str(sunset) + "\n" + "Wind Speed: " + str(wind)
    
    label1.config(text=final_info)
    label2.config(text=final_data)

canvas = tk.Tk()
canvas.geometry("600x500")
canvas.title("Weather App")

f = ("poppins", 15, "bold")
t = ("poppins", 35, "bold")

textfield = tk.Entry(canvas, font=t)
textfield.pack(pady=20)
textfield.focus()
textfield.bind('<Return>', lambda x: getWeather())
label1 = tk.Label(canvas, font=t)
label1.pack()

label2 = tk.Label(canvas, font=f)
label2.pack()

canvas.mainloop()