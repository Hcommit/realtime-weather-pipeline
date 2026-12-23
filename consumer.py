import json
import os
from datetime import datetime

import snowflake.connector
from dotenv import load_dotenv
from kafka import KafkaConsumer

load_dotenv()   # reads the .env file in this folder

# Log in to Snowflake with the private key file
conn = snowflake.connector.connect(
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    user=os.getenv("SNOWFLAKE_USER"),
    authenticator="SNOWFLAKE_JWT",
    private_key_file=os.getenv("SNOWFLAKE_KEY_FILE"),
    warehouse="COMPUTE_WH",
    database="weather_db",
    schema="public",
)

# Read messages from the weather_data topic in Kafka
consumer = KafkaConsumer(
    "weather_data",
    bootstrap_servers="localhost:9092",
    group_id="snowflake-loader",
    auto_offset_reset="earliest",
    enable_auto_commit=False,
    value_deserializer=lambda v: json.loads(v),
)

print("Connected. Waiting for messages...")

for msg in consumer:
    d = msg.value

    # Turn "2026-12-22T01:30:00.000Z" into a real date and time
    report_time = datetime.strptime(d["report_time"], "%Y-%m-%dT%H:%M:%S.%fZ")

    # Save one row in the Snowflake table
    conn.cursor().execute(
        "INSERT INTO weather (city, temp, report_time) VALUES (%s, %s, %s)",
        (d["city"], d["temp"], report_time),
    )

    consumer.commit()   # tell Kafka this message is safely saved
    print("Saved:", d)