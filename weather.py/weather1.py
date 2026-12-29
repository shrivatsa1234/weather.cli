import json
import urllib.request

api_url = "https://api.open-meteo.com/v1/forecast?latitude=12.9172&longitude=74.856&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m"


def fetch_weather(url: str) -> dict:
    with urllib.request.urlopen(url, timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))


def display_weather(payload: dict, hours: int = 24) -> None:
    hourly = payload["hourly"]
    times = hourly["time"][:hours]
    temps = hourly["temperature_2m"][:hours]
    humidity = hourly["relative_humidity_2m"][:hours]
    wind = hourly["wind_speed_10m"][:hours]

    for time, temp, rh, spd in zip(times, temps, humidity, wind):
        print(f"{time}|{temp}°C|{rh}% RH |{spd} Km/h")


if __name__ == "__main__":
    data = fetch_weather(api_url)
    display_weather(data)
