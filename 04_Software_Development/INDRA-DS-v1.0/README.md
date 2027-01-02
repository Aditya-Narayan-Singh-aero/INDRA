# I.N.D.R.A. - Integrated Network for Denied-Environment Relay Avionics

## Day 8 • Optical text and offline replay

In the existing environment use Streamlit with fragment support (1.37 or later). Launch `python -m streamlit run dashboard/app.py --server.address 127.0.0.1`. Select **Recorded Trials** to replay success, interruption or startup failure, or **Optical Link → Replay HELLO** for the five-byte example. No boards are required for replay.

Live mode also requires the matching Day 8 serial reader in `dashboard/pages/d08/INDRA_Text.py` and firmware. They are pending verification in this snapshot. The optional webcam preview uses desktop OpenCV. Keep generated camera and serial logs private until reviewed.

## Day 4 • 28–29 December 2026 IST

Run `python -m streamlit run dashboard/app.py`. Select **Optical Receiver** in the sidebar, close Serial Monitor and click **Connect COM8**. Allow 25 seconds for synchronization. Disconnect and download the CSV before closing. The original main page still plots synthetic data. The legacy hardware description below is separate from this bench setup.

[Eight sketches](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/INDRA_D04_Arduino) · [Optical Receiver](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/dashboard/pages/01_Optical_Receiver.py) · [Report](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_Verification_Report_2026-12-29.pdf)

## Earlier design notes

**Defense-Grade Swarm Communications Architecture via Directional Optical Telemetry (Li-Fi)**

---

## 👥 Team Roles & Architecture

### 1. Subsystem 2: Aerospace & Hardware (Lead: Aditya)
* **Path:** `firmware/indra_avionics/indra_avionics.ino`
* **Features:**
  * SG90 2-Axis active-tracking gimbal (Pan D9, Tilt D10).
  * 5mm Li-Fi transmitter LED on Pin D4 with 1" black tape "sniper barrel" shroud.
  * LDR receiver on Pin A0 with 10kΩ potentiometer.
  * L7805 5V power regulation with bonded coin heatsink.
  * Boot sweep optical origin calibration (Pan 45-135°, Tilt 60-120°).
  * 115200 baud non-blocking `<P:θ,T:φ>` parser.
  * Microsecond bit-banged 120 Hz optical carrier transmission with Hamming (7,4) forward error correction.

### 2. Subsystem 3: AI & Machine Learning Brain (Lead: Prince)
* **Paths:**
  * `ai_tracking/flight_sim.py`: 6-DoF flight dynamics bounded by V-n envelope (Roll rate $\le 45^\circ$/s, Pitch rate $\le 30^\circ$/s, Turn radial accel $\le 2.5G$).
  * `ai_tracking/kalman_tracker.py`: Real-time Newtonian Kalman Filter ($[X, Y, Z, V_x, V_y, V_z]$ state vector) + spherical coordinate mapping ($\theta_{\text{pan}}, \phi_{\text{tilt}}$).
  * `ai_tracking/tracker_runner.py`: 50 ms closed-loop tracking stream with expanding spiral search loss-of-lock failsafe.

### 3. Subsystem 4: Data Science & 3D Command Dashboard (Lead: Abhinav)
* **Paths:**
  * `data_pipeline/dsp_filter.py`: 1000 Hz Nyquist sampling, FFT bandpass & notch filter (wipes 0-15 Hz daylight & 45-55 Hz AC room hum, isolates 120 Hz Li-Fi carrier), Hilbert transform envelope demodulation, dynamic Schmitt trigger with percentile hysteresis.
  * `data_pipeline/hamming_decoder.py`: 3-bit header sync (`[1, 0, 1]`), Hamming (7,4) syndrome decoding matrix, auto-repairs corrupted bits, calculates live SNR (dB) and BER.
  * `data_pipeline/signal_generator.py`: High-fidelity synthetic optical channel with noise and bit-flip injection for offline simulation.
  * `data_pipeline/serial_bridge.py`: Hardware USB serial bridge connecting physical Arduino to the dashboard.
  * `dashboard/app.py`: Defense-grade 3D Digital Twin Command Dashboard (Streamlit & Plotly):
    * **Component 1 (3D Battlespace):** Real-time 3D dual-drone flight visualization with dynamic Li-Fi optical vector beam.
    * **Component 2 (SIGINT Scope):** Dual-trace oscilloscope comparing raw noisy LDR voltages against clean digitized square waves.
    * **Component 3 (Matrix Terminal):** Fast-scrolling flight telemetry logs.
    * **Electronic Warfare Demo:** "SIMULATE WIDE-BAND RF JAMMING" toggle demonstrating autonomous failover to Li-Fi.
    * **Tactical Failsafe:** W/A/S/D manual gimbal steering override.

---

## 🚀 Quick Start Guide

### 1. Test All Mathematics (Abhinav's Pipeline)
```powershell
python test_pipeline.py
```

### 2. Test AI Kalman Tracking Engine (Prince's Module)
```powershell
python ai_tracking/tracker_runner.py
```

### 3. Launch 3D Command Dashboard
```powershell
python -m streamlit run dashboard/app.py
```
*(Or double-click `run_dashboard.bat` in Windows Explorer)*

---
