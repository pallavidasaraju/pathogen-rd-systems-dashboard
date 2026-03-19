import pandas as pd


def build_experiment_runs():
    rows = [
        ("RUN-001", "Cartridge Prep", "pressure", "Respiratory Panel", 7.4, 82, "none", "stable"),
        ("RUN-002", "Thermal Control", "temperature", "Hospital Sentinel Panel", 6.9, 76, "heater drift", "watch"),
        ("RUN-003", "Sequencing Interface", "optical", "Respiratory Panel", 8.2, 88, "none", "stable"),
        ("RUN-004", "Fluidics Loop", "flow", "ICU Pathogen Panel", 5.8, 67, "bubble carryover", "investigate"),
        ("RUN-005", "Cartridge Prep", "pressure", "ICU Pathogen Panel", 7.1, 79, "none", "stable"),
        ("RUN-006", "Sequencing Interface", "optical", "Hospital Sentinel Panel", 8.5, 91, "none", "stable"),
        ("RUN-007", "Thermal Control", "temperature", "Respiratory Panel", 6.3, 72, "sensor lag", "watch"),
        ("RUN-008", "Fluidics Loop", "flow", "Hospital Sentinel Panel", 5.5, 64, "valve variance", "investigate"),
    ]
    return pd.DataFrame(
        rows,
        columns=[
            "run_id",
            "module",
            "sensor_channel",
            "pathogen_panel",
            "signal_to_noise",
            "yield_score",
            "failure_mode",
            "status",
        ],
    )


def build_module_summary(runs: pd.DataFrame):
    summary = (
        runs.groupby("module", as_index=False)
        .agg(
            run_count=("run_id", "count"),
            mean_signal_to_noise=("signal_to_noise", "mean"),
            failure_count=("failure_mode", lambda s: (s != "none").sum()),
        )
    )
    summary["mean_signal_to_noise"] = summary["mean_signal_to_noise"].round(2)
    return summary


def build_sensor_health_table(runs: pd.DataFrame):
    sensor_health = (
        runs.groupby("sensor_channel", as_index=False)
        .agg(
            mean_yield_score=("yield_score", "mean"),
            flagged_runs=("status", lambda s: s.isin(["watch", "investigate"]).sum()),
        )
    )
    sensor_health["mean_yield_score"] = sensor_health["mean_yield_score"].round(1)
    sensor_health["instability_flag"] = sensor_health["flagged_runs"] > 0
    return sensor_health[["sensor_channel", "mean_yield_score", "instability_flag"]]
