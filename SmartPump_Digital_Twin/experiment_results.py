
import pandas as pd
from pathlib import Path

Path("results").mkdir(exist_ok=True)

# LOAD PROJECT RESULTS
data = pd.read_csv("data/pump_sensor_cleaned.csv")

fault_summary = pd.read_csv(
    "results/fault_summary.csv"
)

business_summary = pd.read_csv(
    "results/business_impact_summary.csv"
)

ml_results = pd.read_csv(
    "results/ml_anomaly_predictions.csv"
)

# DATASET INFORMATION
dataset_results = pd.DataFrame({
    "Metric": [
        "Total Sensor Readings",
        "Number of Sensor Parameters",
        "Number of Fault Categories"
    ],
    "Value": [
        len(data),
        6,
        data["Fault_Type"].nunique()
    ]
})

# MACHINE LEARNING INFORMATION
ml_summary = pd.DataFrame({
    "Metric": [
        "Total ML Test Predictions",
        "Normal Predictions",
        "Anomaly Predictions"
    ],
    "Value": [
        len(ml_results),
        (ml_results["Predicted_Status"] == "Normal").sum(),
        (ml_results["Predicted_Status"] == "Anomaly").sum()
    ]
})

# SAVE EXPERIMENT RESULTS
with open("results/experiment_results.txt", "w") as file:

    file.write("INDUSTRIAL PUMP DIGITAL TWIN\n")
    file.write("EXPERIMENTAL RESULTS\n")
    file.write("============================\n\n")

    file.write("1. DATASET INFORMATION\n")
    file.write(dataset_results.to_string(index=False))
    file.write("\n\n")

    file.write("2. FAULT ANALYSIS\n")
    file.write(fault_summary.to_string(index=False))
    file.write("\n\n")

    file.write("3. MACHINE LEARNING RESULTS\n")
    file.write(ml_summary.to_string(index=False))
    file.write("\n\n")

    file.write("4. BUSINESS IMPACT\n")
    file.write(business_summary.to_string(index=False))
    file.write("\n\n")

print("Experiment results generated successfully!")
print("File: results/experiment_results.txt")
