from kafka import KafkaProducer
import json
import time
import random
print("Producer started")
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

while True:
    data = {
        "sensor_id": random.randint(1, 5),
        "temperature": round(random.uniform(20, 35), 2),
        "humidity": round(random.uniform(30, 70), 2)
    }

    producer.send("sensor-data", data)

    print("Sent:", data)

    time.sleep(2)