def detect_anomaly(row):

    problems = []

    # Temperature checking
    if row["Temperature"] > 75:
        problems.append("High Temperature")

    # Vibration checking
    if row["Vibration"] > 4:
        problems.append("High Vibration")

    # Pressure checking
    if row["Pressure"] < 4.5:
        problems.append("Low Pressure")

    # RPM checking
    if row["RPM"] < 1350:
        problems.append("Low RPM")

    # Flow rate checking
    if row["Flow_Rate"] < 85:
        problems.append("Low Flow Rate")

    # Motor current checking
    if row["Motor_Current"] > 9:
        problems.append("High Motor Current")

    # Return detected problems
    if problems:

        return ", ".join(problems)

    return "Normal"
