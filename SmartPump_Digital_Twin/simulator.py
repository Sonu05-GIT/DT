import numpy as np
import pandas as pd


def generate_sensor_data(n=1000, seed=None):

    # Step 1: Create random number generator
    rng = np.random.default_rng(seed)

    # Step 2: Generate normal pump sensor readings
    temperature = rng.normal(60, 3, n)

    vibration = rng.normal(2.0, 0.25, n)

    pressure = rng.normal(5.5, 0.2, n)

    rpm = rng.normal(1500, 20, n)

    flow_rate = rng.normal(100, 3, n)

    motor_current = rng.normal(7.5, 0.3, n)

    # Step 3: Initially, all readings are normal
    fault_type = np.full(n, "Normal", dtype=object)

    # Step 4: Define different machine faults
    fault_names = [
        "Overheating",
        "Leakage",
        "Blockage",
        "Bearing Fault",
        "Motor Overload"
    ]

    # Step 5: Create fault periods
    fault_length = max(1, int(n * 0.06))

    fault_starts = np.linspace(
        int(n * 0.12),
        int(n * 0.72),
        len(fault_names),
        dtype=int
    )

    # Step 6: Simulate each fault
    for fault, start in zip(fault_names, fault_starts):

        end = min(start + fault_length, n)

        indices = np.arange(start, end)

        # Gradually increase fault severity
        severity = np.linspace(0.2, 1.0, len(indices))

        # Mark fault labels
        fault_type[indices] = fault

        if fault == "Overheating":

            temperature[indices] += 20 * severity

            vibration[indices] += 0.8 * severity

            motor_current[indices] += 0.8 * severity

        elif fault == "Leakage":

            pressure[indices] -= 1.8 * severity

            flow_rate[indices] -= 25 * severity

        elif fault == "Blockage":

            flow_rate[indices] -= 35 * severity

            vibration[indices] += 1.5 * severity

        elif fault == "Bearing Fault":

            vibration[indices] += 4.5 * severity

            temperature[indices] += 8 * severity

        elif fault == "Motor Overload":

            motor_current[indices] += 3.5 * severity

            temperature[indices] += 13 * severity

            rpm[indices] -= 80 * severity

    # Step 7: Generate timestamps
    timestamps = pd.date_range(
        start="2026-12-03 10:00:00",
        periods=n,
        freq="s"
    )

    # Step 8: Create final dataset
    data = pd.DataFrame({

        "Timestamp": timestamps,

        "Temperature": temperature,

        "Vibration": vibration,

        "Pressure": pressure,

        "RPM": rpm,

        "Flow_Rate": flow_rate,

        "Motor_Current": motor_current,

        "Fault_Type": fault_type

    })

    return data


# Step 9: Test the simulator
if __name__ == "__main__":

    data = generate_sensor_data(1000, seed=42)

    print("\nINDUSTRIAL PUMP SENSOR DATA")

    print(data.head(10))

    print("\nFAULT DISTRIBUTION")

    print(data["Fault_Type"].value_counts())

  # Save dataset
    import os

  # Create data folder if it does not exist
    os.makedirs("data", exist_ok=True)

  # Save generated sensor data
    data.to_csv(
     "data/pump_sensor_data.csv",
     index=False
    )

    print("Sensor data saved successfully!")

    print("\nDataset saved successfully!")
