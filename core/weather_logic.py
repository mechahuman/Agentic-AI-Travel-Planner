import requests

CITY_COORDINATES = {
    "Goa": (15.2993, 74.1240),
    "Delhi": (28.6139, 77.2090),
    "Mumbai": (19.0760, 72.8777),
    "Bangalore": (12.9716, 77.5946),
    "Chennai": (13.0827, 80.2707),
    "Hyderabad": (17.3850, 78.4867),
    "Kolkata": (22.5726, 88.3639),
    "Jaipur": (26.9124, 75.7873)
}


def get_weather(city: str, num_days: int):
    if city not in CITY_COORDINATES:
        return []

    latitude, longitude = CITY_COORDINATES[city]

    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        "&daily=temperature_2m_max,weathercode"
        "&timezone=auto"
    )

    response = requests.get(url)
    data = response.json()

    temperatures = data["daily"]["temperature_2m_max"][:num_days]
    weather_codes = data["daily"]["weathercode"][:num_days]

    weather = []

    for day in range(num_days):
        weather.append({
            "day": day + 1,
            "max_temperature": temperatures[day],
            "condition": interpret_weather_code(weather_codes[day])
        })

    return weather


def interpret_weather_code(code):
    if code == 0:
        return "Clear sky"
    if code in [1, 2]:
        return "Partly cloudy"
    if code == 3:
        return "Overcast"
    if code in [45, 48]:
        return "Foggy"
    if code in [51, 53, 55]:
        return "Light drizzle"
    if code in [61, 63, 65]:
        return "Rain"
    if code in [71, 73, 75]:
        return "Snow"
    return "Unknown"
