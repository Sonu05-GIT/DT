
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

from anomaly import detect_anomaly

# CREATE RESULTS FOLDER
Path("results").mkdir(exist_ok=True)

# LOAD CLEANED SENSOR DATA
data = pd.read_csv("data/pump_sensor_cleaned.csv")

data["Timestamp"] = pd.to_datetime(data["Timestamp"])

# DETECT ABNORMAL READINGS
data["Status"] = data.apply(detect_anomaly, axis=1)

# SORT DATA BY TIME
data = data.sort_values("Timestamp").reset_index(drop=True)

# IDENTIFY ANOMALY EVENTS
data["Is_Anomaly"] = data["Status"] != "Normal"

data["Previous_Anomaly"] = (
    data["Is_Anomaly"].shift(1, fill_value=False)
)

# A NEW EVENT STARTS WHEN ANOMALY CHANGES FROM FALSE TO TRUE
data["New_Event"] = (
    data["Is_Anomaly"] & ~data["Previous_Anomaly"]
)

total_events = int(data["New_Event"].sum())

print("\nINDUSTRIAL PUMP BUSINESS IMPACT ANALYSIS")
print("----------------------------------------")
print("Total Sensor Readings:", len(data))
print("Detected Anomaly Events:", total_events)

# ILLUSTRATIVE BUSINESS ASSUMPTIONS
# These values are examples, not real factory measurements.

baseline_downtime_per_event = 15
baseline_scrap_per_event = 2

# ASSUMED BENEFIT OF DIGITAL TWIN
downtime_reduction_rate = 0.40
scrap_reduction_rate = 0.30

# BEFORE DIGITAL TWIN
downtime_before = (
    total_events * baseline_downtime_per_event
)

scrap_before = (
    total_events * baseline_scrap_per_event
)

# AFTER DIGITAL TWIN
downtime_after = (
    downtime_before * (1 - downtime_reduction_rate)
)

scrap_after = (
    scrap_before * (1 - scrap_reduction_rate)
)

# SAVINGS
downtime_saved = downtime_before - downtime_after
scrap_saved = scrap_before - scrap_after

# CALCULATE REDUCTION PERCENTAGES
downtime_reduction = (
    (downtime_saved / downtime_before) * 100
    if downtime_before > 0 else 0
)

scrap_reduction = (
    (scrap_saved / scrap_before) * 100
    if scrap_before > 0 else 0
)

# CREATE SUMMARY TABLE
summary = pd.DataFrame({
    "Business Metric": [
        "Estimated Downtime (minutes)",
        "Estimated Scrap Units"
    ],
    "Before Digital Twin": [
        downtime_before,
        scrap_before
    ],
    "After Digital Twin": [
        downtime_after,
        scrap_after
    ],
    "Estimated Savings": [
        downtime_saved,
        scrap_saved
    ],
    "Reduction Percentage": [
        downtime_reduction,
        scrap_reduction
    ]
})

summary = summary.round(2)

print("\nBUSINESS IMPACT SUMMARY")
print(summary.to_string(index=False))

# SAVE RESULTS
summary.to_csv(
    "results/business_impact_summary.csv",
    index=False
)

# DOWNTIME COMPARISON GRAPH
plt.figure(figsize=(8, 5))

plt.bar(
    ["Before Digital Twin", "After Digital Twin"],
    [downtime_before, downtime_after]
)

plt.title("Estimated Machine Downtime Comparison")
plt.ylabel("Downtime (Minutes)")
plt.tight_layout()

plt.savefig("results/downtime_comparison.png")
plt.close()

# SCRAP COMPARISON GRAPH
plt.figure(figsize=(8, 5))

plt.bar(
    ["Before Digital Twin", "After Digital Twin"],
    [scrap_before, scrap_after]
)

plt.title("Estimated Scrap Production Comparison")
plt.ylabel("Scrap Units")
plt.tight_layout()

plt.savefig("results/scrap_comparison.png")
plt.close()

print("\nBUSINESS IMPACT ANALYSIS COMPLETED!")
print("Files saved in the results folder:")
print("1. business_impact_summary.csv")
print("2. downtime_comparison.png")
print("3. scrap_comparison.png")
