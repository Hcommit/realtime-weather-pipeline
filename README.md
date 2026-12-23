# Real-Time Weather Pipeline

A real-time API streaming pipeline. It fetches live airport weather data from the AviationWeather API, streams it through Kafka, and loads it into Snowflake, where it is analysed with SQL.

```
AviationWeather API -> producer.py -> Kafka -> consumer.py -> Snowflake -> SQL queries
```

## How it works

| Part | Role |
|---|---|
| AviationWeather API | Source of live airport temperature readings (METAR) for Bengaluru, Mumbai, Delhi, Chennai and Kolkata |
| `producer.py` | Fetches the readings every 10 minutes and sends them to the Kafka topic `weather_data` |
| Kafka (Docker) | Holds the messages, so nothing is lost if the consumer or Snowflake is stopped |
| `consumer.py` | Reads messages from Kafka and inserts them into a Snowflake table |
| Snowflake | Stores the data; SQL scripts clean it and answer questions about it |

## Project structure

```
.
├── producer.py        # API -> Kafka
├── consumer.py        # Kafka -> Snowflake
├── make_key.py        # creates the key pair for Snowflake login (run once)
├── fetch_weather.py   # first test script (Open-Meteo API)
├── sql/
│   ├── setup.sql      # warehouse, database, table, clean view, pipeline user
│   └── queries.sql    # analysis queries
├── .env.example       # template for your settings
├── requirements.txt
└── realtime-weather-pipeline-walkthrough.pdf
```

## Setup

**Requirements:** Python 3, Docker, and a Snowflake account.

1. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
2. Start Kafka and create the topic:
   ```
   docker run -d --name kafka -p 9092:9092 apache/kafka:latest
   docker exec kafka /opt/kafka/bin/kafka-topics.sh --create --topic weather_data --bootstrap-server localhost:9092
   ```
3. Create the key pair for Snowflake (run once only, because every run creates a new key):
   ```
   python make_key.py
   ```
   This saves the private key as `rsa_key.p8` and prints the public key.
4. In Snowflake, run `sql/setup.sql`, replacing `<your_public_key>` with the printed public key.
5. Copy `.env.example` to `.env` and fill in your Snowflake account and user.
6. Run the producer, then the consumer, in two terminals:
   ```
   python producer.py
   python consumer.py
   ```
7. Run the queries in `sql/queries.sql` in Snowflake.

## Example queries

- Latest reading for each city
- Cities ranked by average temperature
- Minimum and maximum temperature per city
- Temperature change since the previous reading
- Readings converted to Indian time (data is stored in UTC)

## Notes

- Airports report about every 30 minutes, while the producer fetches every 10 minutes, so some readings repeat. The `weather_clean` view removes the duplicates.
- Readings are airport measurements, so they can differ slightly from the city centre.
- `.env` and `rsa_key.p8` hold secrets and are listed in `.gitignore`. Never commit them.

## Possible improvements

- Use Snowflake's official Kafka connector instead of a custom consumer
- Remove duplicates before saving
- Run the pipeline on a cloud server
- Add an API and dashboard on top of Snowflake
