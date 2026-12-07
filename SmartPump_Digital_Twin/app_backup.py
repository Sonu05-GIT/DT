import streamlit as st
import pandas as pd
import plotly.express as px
from realtime import generate_live_reading
import time

from simulator import generate_sensor_data
from anomaly import detect_anomaly
from kpi import calculate_kpis


# Page configuration
st.set_page_config(
    page_title="SmartPump Digital Twin",
    page_icon="🏭",
    layout="wide"
)


# Dashboard heading
st.title("🏭 SmartPump Digital Twin")

st.subheader(
    "Manufacturing Quality Control & Machine Monitoring"
)


# Generate sensor data
if "data" not in st.session_state:

   st.session_state.data = generate_sensor_data(1000)


# Generate new simulation
if st.button("Generate New Simulation"):

    st.session_state.data = generate_sensor_data(1000)


data = st.session_state.data.copy()


# Detect anomalies
data["Status"] = data.apply(
    detect_anomaly,
    axis=1
)


# Calculate KPIs
kpis = calculate_kpis(data)


# Main dashboard metrics
st.subheader("Machine Performance Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Readings",
    kpis["Total Readings"]
)

c2.metric(
    "Anomalies",
    kpis["Anomalies"]
)

c3.metric(
    "Anomaly Rate",
    f'{kpis["Anomaly Rate (%)"]}%'
)

c4.metric(
    "Estimated Downtime",
    f'{kpis["Estimated Downtime (min)"]} min'
)


st.divider()


# Sensor monitoring
st.subheader("Real-Time Sensor Monitoring")

sensor_options = [
    "Temperature",
    "Vibration",
    "Pressure",
    "RPM",
    "Flow_Rate",
    "Motor_Current"
]

selected_sensor = st.selectbox(
    "Select Sensor",
    sensor_options
)


# Sensor graph
fig = px.line(
    data,
    x="Timestamp",
    y=selected_sensor,
    title=f"{selected_sensor} Monitoring"
)

st.plotly_chart(
    fig,
    width="stretch"
)


# Machine status
st.subheader("Machine Health Status")

abnormal = data[
    data["Status"] != "Normal"
]

if len(abnormal) > 0:

    st.warning(
        f"⚠ {len(abnormal)} abnormal readings detected"
    )

else:

    st.success(
        "Machine operating normally"
    )


# Fault Distribution
st.subheader("Fault Type Distribution")

fault_counts = (
    data["Fault_Type"]
    .value_counts()
    .rename_axis("Fault Type")
    .reset_index(name="Readings")
)

fault_fig = px.bar(
    fault_counts,
    x="Fault Type",
    y="Readings",
    color="Fault Type",
    title="Distribution of Pump Operating Conditions"
)

st.plotly_chart(
    fault_fig,
    width="stretch"
)

# Anomaly records
st.subheader("Anomaly Records")

st.dataframe(
    abnormal,
    width="stretch"
)


# Complete dataset
st.subheader("Complete Sensor Dataset")

st.dataframe(
    data,
    width="stretch"
)


# Business impact
st.subheader("Manufacturing Impact")

c1, c2 = st.columns(2)

c1.metric(
    "Estimated Scrap Units",
    kpis["Estimated Scrap Units"]
)

c2.metric(
    "Estimated Downtime",
    f'{kpis["Estimated Downtime (min)"]} minutes'
)


# Download dataset
csv = data.to_csv(index=False)

st.download_button(
    label="Download Sensor Dataset",
    data=csv,
    file_name="pump_sensor_data.csv",
    mime="text/csv"
)





# --------------------------------
# REAL-TIME MONITORING SECTION
# --------------------------------

st.header("Real-Time Pump Monitoring")

if "live_data" not in st.session_state:
    st.session_state.live_data = []

if st.button("Generate New Live Reading"):

    new_reading = generate_live_reading()

    st.session_state.live_data.append(new_reading)

    # Keep only the latest 50 readings
    st.session_state.live_data = (
        st.session_state.live_data[-50:]
    )

if st.session_state.live_data:

    live_df = pd.DataFrame(st.session_state.live_data)

    latest = live_df.iloc[-1]

    st.subheader("Latest Pump Status")

    st.metric(
        "Temperature",
        f"{latest['Temperature']} °C"
    )

    st.metric(
        "Efficiency",
        f"{latest['Efficiency_Percent']} %"
    )

    st.write("Pump Condition:", latest["Status"])

    st.subheader("Live Temperature Trend")

    st.line_chart(
        live_df.set_index("Timestamp")["Temperature"]
    )

    st.subheader("Live Sensor Readings")

    st.dataframe(
        live_df,
        use_container_width=True
    )

else:

    st.info("Click Generate New Live Reading to start monitoring.")
