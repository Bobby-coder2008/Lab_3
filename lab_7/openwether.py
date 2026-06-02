from requests import get

API_KEY = "6c325b291ceb3a5974b944ebefb33105"


while True:
    city_name = input("Введите название города, с большой буквы на латинице: ")

    if city_name.lower() == "exit" or city_name == "0":
        break

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}&units=metric&lang=ru"

    response = get(url)

    if response.status_code == 200:
        data = response.json()

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        weather_description = data["weather"][0]["description"]

        print(f"Погода в городе {city_name}: {weather_description}")
        print(f"Температура: {temperature}°C")
        print(f"Влажность: {humidity}%")
        print(f"Давление: {pressure} гПа")
    else:
        print("Ошибка при получении данных. Проверьте название города или API ключ.")