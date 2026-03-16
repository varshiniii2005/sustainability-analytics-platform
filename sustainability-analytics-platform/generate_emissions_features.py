import pandas as pd
import random

rows = []

for i in range(500):

    traffic = random.uniform(10,100)
    industry = random.uniform(20,120)
    temperature = random.uniform(18,35)
    humidity = random.uniform(30,70)

    emissions = (
        traffic*0.3 +
        industry*0.4 +
        temperature*0.2 +
        humidity*0.1 +
        random.uniform(-5,5)
    )

    rows.append({
        "traffic_density": traffic,
        "industrial_activity": industry,
        "temperature": temperature,
        "humidity": humidity,
        "emissions": emissions
    })

df = pd.DataFrame(rows)

df.to_csv("emissions_features.csv", index=False)

print("Dataset created")