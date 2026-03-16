import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("emissions_data.csv")

plt.plot(data["emissions"])
plt.title("Emission Trends")
plt.xlabel("Time")
plt.ylabel("Emissions")

plt.show()