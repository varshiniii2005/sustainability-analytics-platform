import pandas as pd
from sklearn.ensemble import IsolationForest

data = pd.read_csv("emissions_data.csv")

model = IsolationForest(contamination=0.05)

data["anomaly"] = model.fit_predict(data[["emissions"]])

anomalies = data[data["anomaly"] == -1]

print("Anomalies detected:")
print(anomalies)