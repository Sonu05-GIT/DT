
import time
import numpy as np
import pandas as pd

from simulator import generate_sensor_data
from anomaly import detect_anomaly

# --------------------------------
# STEP 1: Generate sensor readings
# --------------------------------

def generate_live_reading():

    # Generate one new sensor reading
    data = generate_sensor_data(n=1)

    row = data.iloc[0].copy()

    # --------------------------------
    # STEP 2: Calculate hydraulic power
    # --------------------------------

    flow_m3_s = row["Flow_Rate"] / 3600

    hydraulic_power = (
        1000 * 9.81 * flow_m3_s * 20
    )

    input_power = 10000

    efficiency = (
        hydraulic_power / input_power
    ) * 100

    # --------------------------------
    # STEP 3: Detect anomaly
    # --------------------------------

    status = detect_anomaly(row)

    # --------------------------------
    # STEP 4: Prepare output
    # --------------------------------

    result = {
        "Timestamp": pd.Timestamp.now(),
        "Temperature": round(row["Temperature"], 2),
        "Vibration": round(row["Vibration"], 2),
        "Pressure": round(row["Pressure"], 2),
        "RPM": round(row["RPM"], 2),
        "Flow_Rate": round(row["Flow_Rate"], 2),
        "Motor_Current": round(row["Motor_Current"], 2),
        "Hydraulic_Power_W": round(hydraulic_power, 2),
        "Efficiency_Percent": round(efficiency, 2),
        "Status": status
    }

    return result


# --------------------------------
# STEP 5: Test live simulation
# --------------------------------

if __name__ == "__main__":

    print("INDUSTRIAL PUMP LIVE MONITORING")
    print("--------------------------------")

    for i in range(10):

        reading = generate_live_reading()

        print("\nReading:", i + 1)

        for key, value in reading.items():
            print(key, ":", value)

        time.sleep(1)
