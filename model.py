# Final IBM Z Datathon Submission Script
# Team: HackHorizon
# Model: CO2 Emissions Predictor

# --- IMPORTS ---
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# --- PART 1: DATA LOADING ---
print("--- Part 1: Loading Data ---")
# IMPORTANT: set correct path of 'CO2_Emissions_Canada.csv'
DATA_FILE = '../../../DataSet/da/CO2_Emissions_Canada.csv'

try:
    df = pd.read_csv(DATA_FILE)
    print("Data loaded successfully.")
except FileNotFoundError:
    print(f"FATAL ERROR: The data file '{DATA_FILE}' was not found.")
    exit() # Exit the script if data isn't found

# --- PART 2: DATA PREPROCESSING ---
print("\n--- Part 2: Preprocessing Data ---")
features = [
    'Engine Size(L)',
    'Cylinders',
    'Fuel Consumption Comb (L/100 km)'
]
target = 'CO2 Emissions(g/km)'

X = df[features]
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("Data preprocessing and splitting complete.")

# --- PART 3: MODEL TRAINING & EVALUATION ---
print("\n--- Part 3: Training and Evaluating Model ---")
model = RandomForestRegressor(n_estimators=100, random_state=42)

print("Training the model...")
model.fit(X_train, y_train)
print("Model training complete.")

print("\nMaking predictions on the test data...")
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)

print("\n--- FINAL MODEL RESULT ---")
print(f"Mean Absolute Error: {mae:.2f} g/km")
print("This means the model's CO2 predictions are, on average, off by only this much.")