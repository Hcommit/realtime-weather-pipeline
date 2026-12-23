import json
import time
import requests
from kafka import KafkaProducer

CITIES = {
    "VOBL": "Bengaluru",
    "VABB": "Mumbai",
    "VIDP": "Delhi",
    "VOMM": "Chennai",
    "VECC": "Kolkata",
}

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)

while True:
    try:
        res = requests.get(
            "https://aviationweather.gov/api/data/metar",
            params={"ids": ",".join(CITIES), "format": "json"},
            timeout=10,
        )
        res.raise_for_status()

        for r in res.json():
            data = {
                "city": CITIES[r["icaoId"]],
                "temp": r.get("temp"),
                "report_time": r.get("reportTime"),
            }
            producer.send("weather_data", data)
            print("Sent:", data)

        producer.flush()
    except Exception as e:
        print("Error:", e)

    time.sleep(300)