import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

data = pd.read_csv("emissions_data.csv")

data["timestamp"] = pd.to_datetime(data["timestamp"])
data.set_index("timestamp", inplace=True)

model = ARIMA(data["emissions"], order=(5,1,0))

model_fit = model.fit()

forecast = model_fit.forecast(steps=24)

print("Next 24 hour emission forecast:")
print(forecast)