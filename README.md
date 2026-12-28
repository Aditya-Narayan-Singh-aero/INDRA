# I.N.D.R.A.

**Integrated Network for Denied-Environment Relay Avionics**

Can a light sensor recover a byte sent by a blinking LED? INDRA explores that question on an Arduino bench and uses Python simulations to study how noise, obstruction and alignment affect optical communication.

[Repository map](00_START_HERE_Drive_Architecture.md) · [Circuit diagram](03_Hardware_Development/D03_Circuit_Diagrams/D03_04_Optical_Loop.pdf) · [Test log](06_Testing_and_Verification/D03_Optical_Test_Log.csv) · [Five-run sketch](04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_optical_five_runs.ino)

## Day 2 sensor test

[Watch on YouTube](https://www.youtube.com/watch?v=avT_se_TzIg) · [Download the 1080p MP4](08_Photos_and_Videos/INDRA_Day2_Final.mp4)

See how the receiver responds to room light, a phone flashlight and a covered sensor. The video pairs the original footage with an LCD close-up. The readings panel summarizes the test separately from the footage.

## What worked on the bench

The Arduino Uno switched a red LED on and off to send each bit. A light-dependent resistor (LDR) converted the light into an analog reading. The Uno averaged 20 samples per bit, compared the result with a threshold and displayed the reconstructed byte on a 16×2 I²C LCD.

| Test | Observation |
| --- | --- |
| Clear light path | Sent 170 and received 170 |
| Blocked light path | Sent 170 and received 0 |
| Earlier repeats at threshold 230 | Some HIGH bits were missed |
| Final five runs at threshold 223 | **30/30 bytes and 240/240 bits matched** |

![Serial monitor showing the final five-run totals](08_Photos_and_Videos/2026-12-26_D03_Evidence/D03_HW_07_Optimized_Optical_Test.png)

One Uno timed both transmission and sampling. The final result covers six byte patterns repeated five times under those conditions. Independent transmitter and receiver clocks remain untested.

## Software and simulation

- [Vision and tracking](04_Software_Development/INDRA-AI-v1.0) contains Python experiments with OpenCV, YOLO and Kalman filtering. The archived calibration differs from the later bench configuration.
- [Signal processing and dashboard](04_Software_Development/INDRA-DS-v1.0) models a noisy optical channel, filters the signal and decodes Hamming (7,4) codewords. The Streamlit and Plotly dashboard visualizes simulated data. Its fixed reliability labels are prototype text.

### Run the software demo

From the repository root, with a Python virtual environment activated and hardware disconnected, run the following commands.

```sh
cd 04_Software_Development/INDRA-DS-v1.0
python -m pip install -r requirements.txt
python test_pipeline.py
python -m streamlit run dashboard/app.py
```

Select **Simulation** in the dashboard. In the terminal, check the recovered bitstream and decoded byte. The demo prints its closing success message unconditionally.

## Project directory

| Folder | Contents |
| --- | --- |
| [01 Project Overview](01_Project_Overview) | Goals and milestones |
| [02 Research and Design](02_Research_and_Design) | Design notes |
| [03 Hardware Development](03_Hardware_Development) | Wiring revisions and circuit diagrams |
| [04 Software Development](04_Software_Development) | Python modules and Arduino sketches |
| [05 Simulations](05_Simulations) | Simulation records |
| [06 Testing and Verification](06_Testing_and_Verification) | Measurements and test procedures |
| [07 Project Reports](07_Project_Reports) | Daily engineering summaries |
| [08 Photos and Videos](08_Photos_and_Videos) | Day 2 video and approved test screenshots |
| [09 Final Assembly](09_Final_Assembly) | Assembly planning |

## Next experiments

Separate the transmitter and receiver onto two boards, repeat the tests under different lighting conditions and measure how often corrupted frames go undetected.
