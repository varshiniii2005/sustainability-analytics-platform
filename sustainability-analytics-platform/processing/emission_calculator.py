import pandas as pd
import json

# Load merged dataset
data = pd.read_csv("data/final_merged_dataset.csv")

# Load emission factors
with open("config/emission_factors.json") as f:
    factors = json.load(f)

electricity_factor = factors["electricity_emission_factor"]
vehicle_factor = factors["vehicle_emission_factor"]
temp_factor = factors["temperature_factor"]

# Example emission calculations

# Electricity emissions
if "electricity_consumption" in data.columns:
    data["electricity_emissions"] = data["electricity_consumption"] * electricity_factor

# Transport emissions
if "vehicles" in data.columns:
    data["transport_emissions"] = data["vehicles"] * vehicle_factor

# Weather influence
if "temperature" in data.columns:
    data["temperature_impact"] = data["temperature"] * temp_factor

# Total emissions
data["total_emissions"] = (
    data.get("electricity_emissions", 0)
    + data.get("transport_emissions", 0)
    + data.get("temperature_impact", 0)
)

# Save result
data.to_csv("data/emissions_dataset.csv", index=False)

print("Emission dataset created successfully")