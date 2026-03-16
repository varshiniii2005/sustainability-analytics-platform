import pandas as pd
import shap
import joblib

data = pd.read_csv("emissions_features.csv")

X = data.drop("emissions", axis=1)

model = joblib.load("emission_model.pkl")

explainer = shap.TreeExplainer(model)

shap_values = explainer.shap_values(X)

shap.summary_plot(shap_values, X)