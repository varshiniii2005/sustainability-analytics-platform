import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import joblib

st.title("🌍 Sustainability Analytics Platform")
st.subheader("Carbon Emission Monitoring Dashboard")

# Load dataset

df = pd.read_csv("emissions_features.csv")

df["timestamp"] = pd.date_range(
    start="2024-01-01",
    periods=len(df),
    freq="H"
)

st.write("### Dataset Preview")
st.dataframe(df.head())

# Emission Trend
st.write("### Emission Trend")

plt.figure()
plt.plot(df.index, df["emissions"])
plt.xlabel("Data Points")
plt.ylabel("CO2 Emissions")
plt.plot(df["timestamp"], df["emissions"])
st.pyplot(plt)

# Feature importance (optional)
st.write("### Feature Correlation")

corr = df.corr()

st.dataframe(corr)

# Load trained model
model = joblib.load("emission_model.pkl")

# Prediction section

# Prediction section
st.write("### Predict Future Emissions")

traffic_density = st.slider("Traffic Density", 0, 2000, 500)
industrial_activity = st.slider("Industrial Activity", 0, 1000, 200)
temperature = st.slider("Temperature", -10, 50, 25)
humidity = st.slider("Humidity", 0, 100, 50)

input_data = pd.DataFrame({
    "traffic_density": [traffic_density],
    "industrial_activity": [industrial_activity],
    "temperature": [temperature],
    "humidity": [humidity]
})

prediction = model.predict(input_data)

st.success(f"Predicted Emission: {prediction[0]:.2f} kg CO₂")
