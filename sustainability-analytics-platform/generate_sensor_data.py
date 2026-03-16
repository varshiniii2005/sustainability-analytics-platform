import pandas as pd
import random

data = []

for _ in range(1000):
    sensor_id = random.randint(1, 5)
    temperature = round(random.uniform(20, 35), 2)
    humidity = round(random.uniform(30, 70), 2)

    data.append({
        "sensor_id": sensor_id,
        "temperature": temperature,
        "humidity": humidity
    })

df = pd.DataFrame(data)

df.to_csv("sensor_data.csv", index=False)

print("Dataset created: sensor_data.csv")
