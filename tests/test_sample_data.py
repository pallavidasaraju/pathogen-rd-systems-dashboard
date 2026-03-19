from sample_data import (
    build_experiment_runs,
    build_module_summary,
    build_sensor_health_table,
)


def test_build_experiment_runs_has_expected_columns():
    runs = build_experiment_runs()

    assert {
        "run_id",
        "module",
        "sensor_channel",
        "pathogen_panel",
        "signal_to_noise",
        "yield_score",
        "failure_mode",
        "status",
    } <= set(runs.columns)
    assert len(runs) >= 8


def test_build_module_summary_reports_counts_and_failures():
    runs = build_experiment_runs()
    summary = build_module_summary(runs)

    assert {"module", "run_count", "mean_signal_to_noise", "failure_count"} <= set(summary.columns)
    assert summary["run_count"].sum() == len(runs)
    assert summary["failure_count"].sum() >= 1


def test_build_sensor_health_table_flags_unstable_channels():
    runs = build_experiment_runs()
    sensor_health = build_sensor_health_table(runs)

    assert {"sensor_channel", "mean_yield_score", "instability_flag"} <= set(sensor_health.columns)
    assert sensor_health["sensor_channel"].nunique() >= 3
    assert sensor_health["instability_flag"].isin([True, False]).all()
