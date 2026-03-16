import pandas as pd

# -------------------------
# Load cleaned datasets
# -------------------------

air = pd.read_csv("data/clean_air.csv")
weather = pd.read_csv("data/clean_weather.csv")
energy = pd.read_csv("data/clean_energy.csv")

# Convert date columns to datetime
air["Date"] = pd.to_datetime(air["Date"])
weather["date"] = pd.to_datetime(weather["date"])
energy["date"] = pd.to_datetime(energy["date"])

# Rename column to match
air.rename(columns={"Date": "date"}, inplace=True)

# -------------------------
# Merge datasets
# -------------------------

merged_data = pd.merge(air, weather, on="date", how="inner")

merged_data = pd.merge(merged_data, energy, on="date", how="inner")

# -------------------------
# Check merged data
# -------------------------

print("Merged Dataset Preview:\n")
print(merged_data.head())

print("\nDataset Shape:")
print(merged_data.shape)

# -------------------------
# Save merged dataset
# -------------------------

merged_data.to_csv("data/final_merged_dataset.csv", index=False)

print("\nMerged dataset saved successfully!")