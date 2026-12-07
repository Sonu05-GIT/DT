
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------
# STEP 1: Load the original dataset
# ---------------------------------

data = pd.read_csv("data/pump_sensor_data.csv")

print("ORIGINAL DATASET")
print("----------------")
print("Dataset shape:", data.shape)
print("\nFirst 5 rows:")
print(data.head())


# ---------------------------------
# STEP 2: Check column information
# ---------------------------------

print("\nCOLUMN INFORMATION")
print("------------------")
data.info()


# ---------------------------------
# STEP 3: Check missing values
# ---------------------------------

print("\nMISSING VALUES")
print("--------------")
print(data.isnull().sum())


# ---------------------------------
# STEP 4: Check duplicate rows
# ---------------------------------

print("\nDUPLICATE ROWS")
print("--------------")
print("Number of duplicates:", data.duplicated().sum())

data = data.drop_duplicates()


# ---------------------------------
# STEP 5: Convert Timestamp
# ---------------------------------

data["Timestamp"] = pd.to_datetime(
    data["Timestamp"],
    errors="coerce"
)

# Remove rows with invalid timestamps
data = data.dropna(subset=["Timestamp"])


# ---------------------------------
# STEP 6: Handle missing values
# ---------------------------------

sensor_columns = [
    "Temperature",
    "Vibration",
    "Pressure",
    "RPM",
    "Flow_Rate",
    "Motor_Current"
]

# Convert sensor columns to numeric values
for column in sensor_columns:
    data[column] = pd.to_numeric(
        data[column],
        errors="coerce"
    )

# Fill missing sensor values with their median
for column in sensor_columns:
    data[column] = data[column].fillna(
        data[column].median()
    )

# Preserve missing fault labels as Unknown
data["Fault_Type"] = data["Fault_Type"].fillna("Unknown")


# ---------------------------------
# STEP 7: Check data after cleaning
# ---------------------------------

print("\nCLEANED DATASET")
print("---------------")
print("Dataset shape:", data.shape)

print("\nMissing values after cleaning:")
print(data.isnull().sum())


# ---------------------------------
# STEP 8: Statistical summary
# ---------------------------------

print("\nSTATISTICAL SUMMARY")
print("-------------------")
print(data[sensor_columns].describe().round(2))


# ---------------------------------
# STEP 9: Fault-wise sensor averages
# ---------------------------------

print("\nAVERAGE SENSOR VALUES BY FAULT")
print("--------------------------------")

print(
    data.groupby("Fault_Type")[sensor_columns]
    .mean()
    .round(2)
)


# ---------------------------------
# STEP 10: Detect outliers using IQR
# ---------------------------------

print("\nOUTLIER DETECTION USING IQR")
print("---------------------------")

for column in sensor_columns:

    Q1 = data[column].quantile(0.25)
    Q3 = data[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = data[
        (data[column] < lower_limit) |
        (data[column] > upper_limit)
    ]

    print(column, "outliers:", len(outliers))


# ---------------------------------
# STEP 11: Sensor distribution plots
# ---------------------------------

data[sensor_columns].hist(
    figsize=(12, 8),
    bins=30
)

plt.suptitle("Distribution of Pump Sensor Readings")
plt.tight_layout()
plt.savefig("results/sensor_distributions.png")
plt.show()


# ---------------------------------
# STEP 12: Boxplot for sensor readings
# ---------------------------------

plt.figure(figsize=(12, 6))

data[sensor_columns].boxplot()

plt.title("Boxplot of Pump Sensor Readings")
plt.ylabel("Sensor Value")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("results/sensor_boxplots.png")
plt.show()


# ---------------------------------
# STEP 13: Correlation heatmap
# ---------------------------------

correlation = data[sensor_columns].corr()

plt.figure(figsize=(9, 7))

plt.imshow(correlation, cmap="coolwarm", vmin=-1, vmax=1)

plt.colorbar(label="Correlation")

plt.xticks(
    range(len(sensor_columns)),
    sensor_columns,
    rotation=45
)

plt.yticks(
    range(len(sensor_columns)),
    sensor_columns
)

plt.title("Correlation Between Pump Sensors")

for i in range(len(sensor_columns)):
    for j in range(len(sensor_columns)):
        plt.text(
            j, i,
            round(correlation.iloc[i, j], 2),
            ha="center",
            va="center"
        )

plt.tight_layout()
plt.savefig("results/sensor_correlation.png")
plt.show()


# ---------------------------------
# STEP 14: Sensor readings over time
# ---------------------------------

plt.figure(figsize=(14, 5))

plt.plot(
    data["Timestamp"],
    data["Temperature"],
    label="Temperature"
)

plt.title("Pump Temperature Over Time")
plt.xlabel("Timestamp")
plt.ylabel("Temperature")
plt.legend()
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("results/temperature_over_time.png")
plt.show()


# ---------------------------------
# STEP 15: Fault distribution
# ---------------------------------

fault_counts = data["Fault_Type"].value_counts()

fault_counts.plot(
    kind="bar",
    figsize=(10, 5)
)

plt.title("Distribution of Pump Fault Types")
plt.xlabel("Fault Type")
plt.ylabel("Number of Readings")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("results/fault_distribution.png")
plt.show()


# ---------------------------------
# STEP 16: Save cleaned dataset
# ---------------------------------

data.to_csv(
    "data/pump_sensor_cleaned.csv",
    index=False
)

print("\nPreprocessing completed successfully!")
print("Cleaned dataset saved in data/pump_sensor_cleaned.csv")
