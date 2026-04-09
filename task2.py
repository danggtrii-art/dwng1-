import json
import os
import urllib.parse
from urllib.request import Request, urlopen
from urllib.error import HTTPError


def main() -> None:
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        api_key = input("Enter your OpenWeather API key: ").strip()

    city = input("Enter municipality name: ").strip()
    if not city:
        print("No municipality provided.")
        return

    query = urllib.parse.quote(city)
    url = (
        f"http://api.openweathermap.org/data/2.5/weather"
        f"?q={query}&appid={api_key}"
    )
    request = Request(url, headers={"User-Agent": "python-urllib/3"})

    try:
        with urlopen(request, timeout=10) as response:
            data = json.load(response)
    except HTTPError as exc:
        print(f"Error fetching weather: {exc.code} {exc.reason}")
        return
    except Exception as exc:
        print(f"Error fetching weather: {exc}")
        return

    weather = data.get("weather")
    main = data.get("main")
    if not weather or not main:
        print("Weather data unavailable for the given municipality.")
        return

    description = weather[0].get("description", "No description")
    temp_kelvin = main.get("temp")
    if temp_kelvin is None:
        print("Temperature data unavailable.")
        return

    temp_celsius = temp_kelvin - 273.15
    print(f"{description.capitalize()}, {temp_celsius:.1f} °C")


if __name__ == "__main__":
    main()
