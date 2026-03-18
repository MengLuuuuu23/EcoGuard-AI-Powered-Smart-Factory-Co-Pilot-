import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Reading the dataset
data = pd.read_csv("data/ai4i2020.csv")

print("Dataset loaded")
print(data.head())

# Choose features and label
X = data[[
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]]

# Label
y = data["Machine failure"]

# Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create the model
model = RandomForestClassifier()

# Train the model
model.fit(X_train, y_train)

print("Model trained")

# Test accuracy
accuracy = model.score(X_test, y_test)

print("Accuracy:", accuracy)

# Save the model 
joblib.dump(model, "../models/model.pkl")

print("Model saved as model.pkl")