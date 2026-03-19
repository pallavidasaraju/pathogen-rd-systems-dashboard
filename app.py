import plotly.express as px
import streamlit as st

from sample_data import build_experiment_runs, build_module_summary, build_sensor_health_table


st.set_page_config(page_title="Pathogen R&D Systems Dashboard", layout="wide")

st.title("Pathogen R&D Systems Dashboard")
st.caption(
    "POC for experiment tracking, module-performance review, and sensor-health analysis "
    "for a pathogen diagnostics instrumentation program."
)

runs = build_experiment_runs()
module_summary = build_module_summary(runs)
sensor_health = build_sensor_health_table(runs)

col1, col2, col3 = st.columns(3)
col1.metric("Prototype Runs", len(runs))
col2.metric("Modules", runs["module"].nunique())
col3.metric("Flagged Runs", runs["status"].isin(["watch", "investigate"]).sum())

st.subheader("Experiment Run Register")
st.dataframe(runs, use_container_width=True)

st.subheader("Module Summary")
st.dataframe(module_summary, use_container_width=True)

module_chart = px.bar(
    module_summary,
    x="module",
    y="mean_signal_to_noise",
    color="failure_count",
    title="Module Performance by Mean Signal-to-Noise",
)
st.plotly_chart(module_chart, use_container_width=True)

st.subheader("Sensor Health")
st.dataframe(sensor_health, use_container_width=True)

sensor_chart = px.scatter(
    runs,
    x="signal_to_noise",
    y="yield_score",
    color="sensor_channel",
    symbol="status",
    hover_data=["run_id", "module", "pathogen_panel", "failure_mode"],
    title="Run-Level Signal vs Yield by Sensor Channel",
)
st.plotly_chart(sensor_chart, use_container_width=True)
