
import requests

def get_weather(city):
    try:
        # Find city location
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {
            "name": city,
            "count": 1
        }

        geo_response = requests.get(
            geo_url, params=geo_params, timeout=10
        )
        geo_response.raise_for_status()
        geo_data = geo_response.json()

        if not geo_data.get("results"):
            print("City not found!")
            return

        location = geo_data["results"][0]
        latitude = location["latitude"]
        longitude = location["longitude"]

        # Get weather information
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m"
        }

        response = requests.get(
            weather_url, params=weather_params, timeout=10
        )
        response.raise_for_status()
        data = response.json()

        current = data["current"]

        print("\n--- WEATHER REPORT ---")
        print("City:", location["name"])
        print("Temperature:", current["temperature_2m"], "°C")
        print("Humidity:", current["relative_humidity_2m"], "%")
        print("Weather Code:", current["weather_code"])
        print("Wind Speed:", current["wind_speed_10m"], "km/h")

    except requests.exceptions.RequestException:
        print("Network error! Please try again.")

city = input("Enter city name: ")
get_weather(city)
