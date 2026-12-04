def calculate_kpis(data):

    total = len(data)

    if total == 0:
        return {
            "Total Readings": 0,
            "Anomalies": 0,
            "Anomaly Rate (%)": 0,
            "Estimated Downtime (min)": 0,
            "Estimated Scrap Units": 0
        }

    # Count abnormal readings
    anomalies = (
        data["Status"] != "Normal"
    ).sum()

    # Calculate anomaly percentage
    anomaly_rate = (
        anomalies / total
    ) * 100

    # Demonstration assumptions
    minutes_per_anomaly = 2

    scrap_per_anomaly = 1

    # Calculate estimated impact
    estimated_downtime = (
        anomalies * minutes_per_anomaly
    )

    estimated_scrap = (
        anomalies * scrap_per_anomaly
    )

    return {

        "Total Readings": total,

        "Anomalies": int(anomalies),

        "Anomaly Rate (%)": round(
            anomaly_rate, 2
        ),

        "Estimated Downtime (min)": (
            estimated_downtime
        ),

        "Estimated Scrap Units": (
            estimated_scrap
        )
    }
