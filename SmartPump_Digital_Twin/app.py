
import streamlit as st
import pandas as pd
import plotly.express as px

from anomaly import detect_anomaly
from kpi import calculate_kpis
from realtime import generate_live_reading

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Industrial Pump Digital Twin",
    page_icon="⚙️",
    layout="wide"
)

st.title("Industrial Pump Digital Twin")
st.caption("IoT and Industry 4.0 - Predictive Monitoring System")

# LOAD DATA
@st.cache_data
def load_data():
    data = pd.read_csv("data/pump_sensor_cleaned.csv")
    data["Timestamp"] = pd.to_datetime(data["Timestamp"])
    data["Status"] = data.apply(detect_anomaly, axis=1)
    return data

data = load_data()

# SIDEBAR NAVIGATION
st.sidebar.title("Navigation")

section = st.sidebar.radio(
    "Select Section",
    [
        "Overview",
        "Sensor Monitoring",
        "Fault Analysis",
        "Machine Learning",
        "Real-Time Monitoring",
        "Data Explorer",
        "Business Impact"
    ]
)

# 1. OVERVIEW
if section == "Overview":

    st.header("Pump Performance Overview")

    kpis = calculate_kpis(data)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Readings", kpis["Total Readings"])
    col2.metric("Anomalies", kpis["Anomalies"])
    col3.metric("Anomaly Rate", str(kpis["Anomaly Rate (%)"]) + "%")
    col4.metric(
        "Estimated Downtime",
        str(kpis["Estimated Downtime (min)"]) + " min"
    )

    st.subheader("Normal vs Abnormal Readings")

    normal_count = (data["Status"] == "Normal").sum()
    abnormal_count = (data["Status"] != "Normal").sum()

    status_data = pd.DataFrame({
        "Status": ["Normal", "Abnormal"],
        "Readings": [normal_count, abnormal_count]
    })

    fig = px.pie(
        status_data,
        names="Status",
        values="Readings",
        title="Pump Operating Status",
        hole=0.4
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Fault Type Distribution")

    fault_counts = data["Fault_Type"].value_counts()

    fig = px.bar(
        x=fault_counts.index,
        y=fault_counts.values,
        labels={"x": "Fault Type", "y": "Readings"},
        title="Simulated Fault Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)


# 2. SENSOR MONITORING
elif section == "Sensor Monitoring":

    st.header("Sensor Monitoring")

    sensor = st.selectbox(
        "Select Sensor",
        [
            "Temperature",
            "Vibration",
            "Pressure",
            "RPM",
            "Flow_Rate",
            "Motor_Current"
        ]
    )

    fig = px.line(
        data,
        x="Timestamp",
        y=sensor,
        title=sensor + " Over Time"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Sensor Statistics")
    st.write(data[sensor].describe())


# 3. FAULT ANALYSIS
elif section == "Fault Analysis":

    st.header("Fault Analysis")

    fault_type = st.selectbox(
        "Select Fault Type",
        data["Fault_Type"].unique()
    )

    fault_data = data[data["Fault_Type"] == fault_type]

    st.write("Selected Fault:", fault_type)
    st.metric("Number of Readings", len(fault_data))

    st.subheader("Fault-wise Sensor Comparison")

    sensor_columns = [
        "Temperature",
        "Vibration",
        "Pressure",
        "RPM",
        "Flow_Rate",
        "Motor_Current"
    ]

    summary = (
        data.groupby("Fault_Type")[sensor_columns]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        summary,
        x="Fault_Type",
        y=sensor_columns,
        barmode="group",
        title="Average Sensor Values by Fault"
    )

    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(fault_data, use_container_width=True)


# 4. MACHINE LEARNING
elif section == "Machine Learning":

    st.header("Machine Learning Anomaly Detection")

    st.info(
        "Isolation Forest model results are generated "
        "by running ml_anomaly.py."
    )

    try:
        ml_results = pd.read_csv(
            "results/ml_anomaly_predictions.csv"
        )

        st.subheader("ML Predictions")
        st.dataframe(ml_results, use_container_width=True)

        prediction_counts = (
            ml_results["Predicted_Status"]
            .value_counts()
            .reset_index()
        )

        prediction_counts.columns = ["Status", "Readings"]

        fig = px.pie(
            prediction_counts,
            names="Status",
            values="Readings",
            title="ML Predicted Status"
        )

        st.plotly_chart(fig, use_container_width=True)

    except FileNotFoundError:
        st.warning(
            "Please run python ml_anomaly.py first."
        )


# 5. REAL-TIME MONITORING
elif section == "Real-Time Monitoring":

    st.header("Live Pump Monitoring")

    if "live_readings" not in st.session_state:
        st.session_state.live_readings = []

    if st.button("Generate New Sensor Reading"):

        reading = generate_live_reading()

        st.session_state.live_readings.append(reading)

        st.session_state.live_readings = (
            st.session_state.live_readings[-50:]
        )

    if st.session_state.live_readings:

        live_data = pd.DataFrame(
            st.session_state.live_readings
        )

        latest = live_data.iloc[-1]

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Temperature",
            str(latest["Temperature"]) + " °C"
        )

        col2.metric(
            "Efficiency",
            str(latest["Efficiency_Percent"]) + "%"
        )

        col3.metric(
            "Pump Status",
            latest["Status"]
        )

        st.subheader("Live Temperature Trend")

        fig = px.line(
            live_data,
            x="Timestamp",
            y="Temperature",
            title="Temperature Monitoring"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Live Sensor Readings")
        st.dataframe(live_data, use_container_width=True)

    else:
        st.info(
            "Click 'Generate New Sensor Reading' "
            "to start monitoring."
        )


# 6. DATA EXPLORER
elif section == "Data Explorer":

    st.header("Pump Sensor Dataset")

    st.write("Dataset Shape:", data.shape)

    st.dataframe(data, use_container_width=True)

    csv = data.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Dataset CSV",
        data=csv,
        file_name="pump_monitoring_data.csv",
        mime="text/csv"
    )




# 7. BUSINESS IMPACT
elif section == "Business Impact":

    st.header("Business Impact Analysis")

    st.info(
        "These are simulated estimates based on assumed "
        "downtime and scrap reduction rates."
    )

    impact = pd.read_csv(
        "results/business_impact_summary.csv"
    )

    st.subheader("Business Impact Summary")

    st.dataframe(impact, use_container_width=True)

    st.subheader("Estimated Downtime Comparison")

    st.image(
        "results/downtime_comparison.png",
        use_container_width=True
    )

    st.subheader("Estimated Scrap Comparison")

    st.image(
        "results/scrap_comparison.png",
        use_container_width=True
    )

    st.success(
        "Business Impact Analysis loaded successfully!"
    )




# FOOTER
st.divider()

st.caption(
    "Industrial Pump Digital Twin | "
    "Academic Simulation Project | M.Tech"
)
