import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")
URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather_by_city(city_name):
    options = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric",  
        "lang": "ru"    
    }
    try:
        response = requests.get(URL, params=options, timeout=5)

        if response.status_code == 200:
            data = response.json()

            city = data["name"]
            country = data["sys"]["country"]
            temperature = data["main"]["temp"]
            description = data["weather"][0]["description"]

            print(f"Местоположение: \"{city}\", \"{country}\":")
            print(f"Температура: {temperature} градусов Цельсия")
            print(f"Подробности: {description}")

        elif response.status_code == 400:
            print("Ошибка 400: некорректный запрос")
        elif response.status_code == 401:
            print("Ошибка 401: неверный API-key")
        elif response.status_code == 404:
            print(f"Ошибка 404: город \"{city_name}\" не найден")
        elif response.status_code >= 500:
            print(f"Ошибка сервера: {response.status_code}")
        else:
            print(f"Ошибка {response.status_code}")

    except requests.exceptions.Timeout:
        print("Ошибка: превышено время ожидания")
    except requests.exceptions.ConnectionError:
        print("Ошибка: не удалось подключиться к серверу")
    except requests.exceptions.RequestException as err:
        print("Ошибка при выполнении запроса: ", err)

if __name__ == "__main__":
    city = input("Введите название города: ").strip()
    get_weather_by_city(city)