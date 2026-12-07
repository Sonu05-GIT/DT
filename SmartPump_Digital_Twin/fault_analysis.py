
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# --------------------------------
# STEP 1: Create results folder
# --------------------------------

Path("results").mkdir(exist_ok=True)


# --------------------------------
# STEP 2: Load Digital Twin results
# --------------------------------

data = pd.read_csv("data/digital_twin_results.csv")

print("\nFAULT IMPACT ANALYSIS")
print("---------------------")


# --------------------------------
# STEP 3: Calculate average values
# --------------------------------

sensor_columns = [
    "Temperature",
    "Vibration",
    "Pressure",
    "RPM",
    "Flow_Rate",
    "Motor_Current",
    "Hydraulic_Power_W",
    "Efficiency_Percent"
]

fault_summary = (
    data.groupby("Fault_Type")[sensor_columns]
    .mean()
    .round(2)
)

print("\nAVERAGE VALUES FOR EACH CONDITION")
print(fault_summary)


# --------------------------------
# STEP 4: Compare faults with normal
# --------------------------------

normal_values = fault_summary.loc["Normal"]

print("\nCOMPARISON WITH NORMAL OPERATION")
print("--------------------------------")

for fault in fault_summary.index:

    if fault == "Normal":
        continue

    print("\nFault:", fault)

    for column in [
        "Temperature",
        "Vibration",
        "Pressure",
        "Flow_Rate",
        "Motor_Current",
        "Efficiency_Percent"
    ]:

        normal = normal_values[column]
        faulty = fault_summary.loc[fault, column]

        if normal != 0:
            change = ((faulty - normal) / abs(normal)) * 100

            print(
                column,
                "Change:",
                round(change, 2),
                "%"
            )


# --------------------------------
# STEP 5: Calculate performance
# --------------------------------

performance = (
    data.groupby("Fault_Type")[
        ["Hydraulic_Power_W", "Efficiency_Percent"]
    ]
    .mean()
    .reset_index()
)

print("\nPUMP PERFORMANCE BY FAULT")
print(performance.round(2))


# --------------------------------
# STEP 6: Plot hydraulic power
# --------------------------------

plt.figure(figsize=(10, 5))

plt.bar(
    performance["Fault_Type"],
    performance["Hydraulic_Power_W"]
)

plt.title("Hydraulic Power Under Different Fault Conditions")
plt.xlabel("Fault Type")
plt.ylabel("Average Hydraulic Power (W)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("results/fault_hydraulic_power.png")
plt.show()


# --------------------------------
# STEP 7: Plot pump efficiency
# --------------------------------

plt.figure(figsize=(10, 5))

plt.bar(
    performance["Fault_Type"],
    performance["Efficiency_Percent"]
)

plt.title("Pump Efficiency Under Different Fault Conditions")
plt.xlabel("Fault Type")
plt.ylabel("Average Efficiency (%)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("results/fault_efficiency.png")
plt.show()


# --------------------------------
# STEP 8: Save analysis results
# --------------------------------

fault_summary.to_csv(
    "results/fault_summary.csv"
)

performance.to_csv(
    "results/fault_performance.csv",
    index=False
)

print("\nFault analysis completed successfully!")
print("Analysis files saved in results folder.")
