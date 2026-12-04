import pandas as pd

from anomaly import detect_anomaly


# Create a normal pump reading
normal_pump = pd.Series({

    "Temperature": 60,
    "Vibration": 2.5,
    "Pressure": 5.5,
    "RPM": 1500,
    "Flow_Rate": 100,
    "Motor_Current": 7.5

})


# Create an abnormal pump reading
faulty_pump = pd.Series({

    "Temperature": 90,
    "Vibration": 7,
    "Pressure": 3.5,
    "RPM": 1250,
    "Flow_Rate": 70,
    "Motor_Current": 10

})


print("Normal Pump Status:")

print(detect_anomaly(normal_pump))


print("\nFaulty Pump Status:")

print(detect_anomaly(faulty_pump))
