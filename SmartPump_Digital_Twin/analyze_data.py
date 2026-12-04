import pandas as pd
import matplotlib.pyplot as plt

# Load simulated sensor data
data = pd.read_csv(
    "data/pump_sensor_data.csv"
)

# Display dataset information
print("Dataset Shape:", data.shape)

print("\nColumn Names:")
print(data.columns.tolist())

# Count fault types
print("\nFault Distribution:")
print(data["Fault_Type"].value_counts())

# Calculate average sensor readings
print("\nAverage Sensor Readings by Fault:")

print(
    data.groupby("Fault_Type")[
        [
            "Temperature",
            "Vibration",
            "Pressure",
            "RPM",
            "Flow_Rate",
            "Motor_Current"
        ]
    ].mean().round(2)
)

# Plot fault distribution
data["Fault_Type"].value_counts().plot(
    kind="bar",
    figsize=(10, 5)
)

plt.title("Industrial Pump Fault Distribution")

plt.xlabel("Fault Type")

plt.ylabel("Number of Readings")

plt.xticks(rotation=30)

plt.tight_layout()

plt.show()
