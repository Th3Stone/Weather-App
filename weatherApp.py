import tkinter as tk
import requests 
import time

def getWeather(event):
    global root         

    city = textfield.get()

    try:
        api = "https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid=b751b8e01d7a61a5b2d6d28129cab14a"
        json_data = requests.get(api).json()

        # City not found
        if json_data.get('cod') != 200:
            raise Exception(json_data.get('message', 'No se encontro la ciudad'))
        
        condition = json_data['weather'][0]['main']
        
        temp = int(json_data['main']['temp'] - 273.15)
        min_temp = int(json_data['main']['temp_min'] - 273.15)
        max_temp = int(json_data['main']['temp_max'] - 273.15)
        pressure = json_data['main']['pressure']
        humidity = json_data['main']['humidity']
        wind_speed = json_data['wind']['speed']
        
        sunrise_time = time.strftime('%I:%M:%S', time.gmtime(json_data['sys']['sunrise'] + 36000))
        sunset_time = time.strftime('%I:%M:%S', time.gmtime(json_data['sys']['sunset'] + 36000))

        final_info = condition + "\n" + str(temp) + "°C"
        final_data = "\n" + 'Max Temp: ' + str(max_temp) + "\n" + 'Min Temp: ' + str(min_temp) + "\n" + 'Pressure: ' + str(pressure) + "\n" + 'Humidity: ' + str(humidity) + '%' + "\n" + 'Wind Speed: ' + str(wind_speed) + "\n" + 'Sunsrise: ' + sunrise_time + "\n" + 'Sunset: ' + sunset_time
        label1.config(text = final_info)
        label2.config(text = final_data)

        # Background
        if condition == 'Clear':
            bg_color = 'light sky blue'
        elif condition == 'Clouds':
            bg_color = 'light gray'
        elif condition == 'Rain' or condition == 'Drizzle':
            bg_color = 'steel blue'
        elif condition == 'Thunderstorm':
            bg_color = 'dark slate gray' 
        elif condition == 'Snow':
            bg_color = 'white'
        else:
            bg_color = 'dim gray'

        root.config(bg=bg_color)
        label1.config(bg=bg_color)
        label2.config(bg=bg_color)

    except Exception as e:
        # Error
        label1.config(text = "Error")
        label2.config(text = f"City Not Found.")
        root.config(bg='red') # Fondo rojo para error
        
# CANVAS SET UP
root = tk.Tk()
root.geometry('600x500')
root.title('Weather App')


root.config(bg='grey') 

f = ('poppins', 15, 'bold')
t = ('poppins', 35, 'bold')

textfield = tk.Entry(root, font= t)
textfield.pack(pady = 20)
textfield.focus()

textfield.bind('<Return>', getWeather)

label1 = tk.Label(root, font= t)
label1.pack()

label2= tk.Label(root, font= f)
label2.pack()

root.mainloop()