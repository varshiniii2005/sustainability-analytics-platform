import pandas as pd

# -------------------------------
# 1. LOAD DATASETS
# -------------------------------

air = pd.read_csv("data/airquality.csv/city_day.csv")
weather = pd.read_csv("data/climate.csv/DailyDelhiClimateTrain.csv")
energy = pd.read_csv("data/energy.csv/AEP_hourly.csv")

print("Datasets loaded successfully\n")

# -------------------------------
# 2. AIR QUALITY PREPROCESSING
# -------------------------------

# Convert date column
air["Date"] = pd.to_datetime(air["Date"])

# Filter Bengaluru data
air = air[air["City"] == "Bengaluru"]

# Select important columns
air = air[["Date","PM2.5","PM10","NO2","CO","AQI"]]

# Handle missing values
air = air.fillna(method="ffill")
air = air.fillna(method="bfill")

print("Air dataset cleaned")
print(air.head())

# -------------------------------
# 3. WEATHER PREPROCESSING
# -------------------------------

# Convert date column
weather["date"] = pd.to_datetime(weather["date"])

# Select required columns
weather = weather[[
    "date",
    "meantemp",
    "humidity",
    "wind_speed",
    "meanpressure"
]]

print("\nWeather dataset cleaned")
print(weather.head())

# -------------------------------
# 4. ENERGY PREPROCESSING
# -------------------------------

# Convert datetime
energy["Datetime"] = pd.to_datetime(energy["Datetime"])

# Extract date
energy["date"] = energy["Datetime"].dt.date

# Convert hourly energy → daily
energy_daily = energy.groupby("date")["AEP_MW"].mean().reset_index()

# Rename column
energy_daily.rename(columns={"AEP_MW":"energy_consumption"}, inplace=True)

print("\nEnergy dataset cleaned")
print(energy_daily.head())

# -------------------------------
# 5. SAVE CLEAN DATASETS
# -------------------------------

air.to_csv("data/clean_air.csv", index=False)
weather.to_csv("data/clean_weather.csv", index=False)
energy_daily.to_csv("data/clean_energy.csv", index=False)

print("\nPreprocessing completed successfully!")
print("Clean datasets saved in data folder")