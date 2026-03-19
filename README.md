# Pathogen R&D Systems Dashboard

This proof-of-concept demonstrates experiment tracking, module performance review, and sensor-health analysis for a pathogen diagnostics instrumentation program.

## What it shows

- A synthetic run register spanning cartridge, thermal, fluidics, and sequencing-interface modules
- Run-level metrics for signal-to-noise, yield score, failure mode, and operating status
- Module summaries that highlight performance and repeated failure patterns
- Sensor-health views that surface unstable channels across prototype experiments

## Why it fits the role

The Ellison Institute of Technology role focuses on structured experiments, data collection from physical systems, Python-based analysis, and collaboration around prototype diagnostic devices. This POC mirrors those themes with a lightweight system-performance dashboard in a pathogen-focused context.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
pytest tests/ -q
```
