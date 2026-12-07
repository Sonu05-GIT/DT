
import pandas as pd

# --------------------------------
# STEP 1: Pump specifications
# --------------------------------

WATER_DENSITY = 1000
GRAVITY = 9.81
PUMP_HEAD = 20
INPUT_POWER = 10000


# --------------------------------
# STEP 2: Load cleaned sensor data
# --------------------------------

data = pd.read_csv("data/pump_sensor_cleaned.csv")


# --------------------------------
# STEP 3: Convert flow rate
# --------------------------------

data["Flow_m3_s"] = data["Flow_Rate"] / 3600


# --------------------------------
# STEP 4: Calculate hydraulic power
# --------------------------------

data["Hydraulic_Power_W"] = (
    WATER_DENSITY
    * GRAVITY
    * data["Flow_m3_s"]
    * PUMP_HEAD
)


# --------------------------------
# STEP 5: Calculate pump efficiency
# --------------------------------

data["Efficiency_Percent"] = (
    data["Hydraulic_Power_W"]
    / INPUT_POWER
) * 100


# --------------------------------
# STEP 6: Determine pump condition
# --------------------------------

def check_pump_condition(row):

    if row["Efficiency_Percent"] < 40:
        return "Poor Performance"

    elif row["Efficiency_Percent"] < 55:
        return "Moderate Performance"

    else:
        return "Good Performance"


data["Pump_Condition"] = data.apply(
    check_pump_condition,
    axis=1
)


# --------------------------------
# STEP 7: Display results
# --------------------------------

print("\nDIGITAL TWIN PUMP RESULTS")
print("-------------------------")

print(data[
    [
        "Flow_Rate",
        "Flow_m3_s",
        "Hydraulic_Power_W",
        "Efficiency_Percent",
        "Pump_Condition"
    ]
].head(10))


# --------------------------------
# STEP 8: Average performance
# --------------------------------

print("\nAVERAGE PUMP PERFORMANCE")

print(
    "Average Hydraulic Power:",
    round(data["Hydraulic_Power_W"].mean(), 2),
    "Watts"
)

print(
    "Average Efficiency:",
    round(data["Efficiency_Percent"].mean(), 2),
    "%"
)


# --------------------------------
# STEP 9: Save Digital Twin results
# --------------------------------

data.to_csv(
    "data/digital_twin_results.csv",
    index=False
)

print("\nDigital Twin Model Completed!")
print("Results saved successfully!")
