# Dashboard and data science snapshot

Existing simulation dashboard, flight visualization, synthetic optical signal generator, FFT filtering, envelope detection, Hamming (7,4) decoding and receiver diagnostics.

## Software-only run

From this directory, using a compatible Python installation:

```sh
python -m venv .venv
# Activate .venv using the command for your operating system.
python -m pip install -r requirements.txt
python test_pipeline.py
python -m streamlit run dashboard/app.py
```

Choose **Simulation** in the dashboard; leave physical controllers disconnected. The Windows launcher is also included. Package ranges are the original project requirements, not a locked environment.

## Contents

- `data_pipeline/`: synthetic channel, signal processing, Hamming decoder, serial bridge.
- `dashboard/`: Streamlit prototype.
- `ai_tracking/`: simulation and Kalman geometry modules.
- `firmware/diagnostics/`: standalone receiver LCD, I²C scanner and LDR diagnostic sketches.

## Verification and limits

The archive preserves the source rather than silently changing its behavior. A software smoke test on 28 December 2026 recovered byte 170 in one synthetic trial, and exhaustive clean/single-bit Hamming nibble checks passed 128/128. The dashboard UI was not relaunched during this repository migration.

Some dashboard labels and printed verification messages (including "Unjammable", "100.0% SECURE" and the fixed post-FEC recovery metric) are prototype display values, **not measured reliability or a security guarantee**. Hamming (7,4) alone does not guarantee multi-bit detection or correction. The example test prints a success banner without asserting all results. Use the recorded observations, not those labels, when evaluating performance.

The archived live actuator-control runner and legacy avionics firmware are excluded pending reconciliation with the current tested version.
