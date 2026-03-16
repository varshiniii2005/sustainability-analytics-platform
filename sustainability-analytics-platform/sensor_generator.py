import json
import random
import time
from datetime import datetime

while True:

    data = {
        "sensor_id": random.randint(1,10),
        "location": random.choice(["Industrial","CityCenter","Residential"]),
        "co2": random.randint(350,500),
        "pm25": random.randint(10,80),
        "temperature": random.randint(20,40),
        "timestamp": str(datetime.now())
    }

    with open("stream_data.json","a") as f:
        f.write(json.dumps(data) + "\n")

    print("Generated:", data)

    time.sleep(2)