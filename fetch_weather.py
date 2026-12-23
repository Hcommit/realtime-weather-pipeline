import requests

CITIES = {
    "Bengaluru": (12.97, 77.59),
    "Mumbai": (19.08, 72.88),
    "Delhi": (28.61, 77.21),
    "Chennai": (13.08, 80.27),
    "Kolkata": (22.57, 88.36),
}

for city, (lat, lon) in CITIES.items():
    res = requests.get("https://api.open-meteo.com/v1/forecast", params={
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m",
        "timezone": "Asia/Kolkata",
    }, timeout=10)
    res.raise_for_status()
    print(city, res.json()["current"]["temperature_2m"], "°C")