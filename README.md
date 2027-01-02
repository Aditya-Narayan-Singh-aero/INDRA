# I.N.D.R.A.

**Integrated Network for Denied-Environment Relay Avionics**

Can a light sensor recover a byte sent by a blinking LED? INDRA explores that question on an Arduino bench and uses Python simulations to study how noise, obstruction and alignment affect optical communication.

[Repository map](00_START_HERE_Drive_Architecture.md) · [Circuit diagram](03_Hardware_Development/D03_Circuit_Diagrams/D03_04_Optical_Loop.pdf) · [Test log](06_Testing_and_Verification/D03_Optical_Test_Log.csv) · [Five-run sketch](04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_optical_five_runs.ino)

## Day 8 • Optical text and offline replay

The LED link delivered INDRA, HELLO and SRM in three successful runs. A blocked transmission retained only S. The combined camera and text test stopped at receiver startup before transmission.

[Report](07_Project_Reports/INDRA_D08_Verification_Report_2027-01-02.md) · [Bench log](06_Testing_and_Verification/D08_Test_Log.csv) · [Offline demo](04_Software_Development/INDRA-DS-v1.0/dashboard/pages/9_Recorded_Trials.py)

## Day 7 • Optical link and receiver tracking

The stationary receiver logged 18/18 clean frames. The camera matched 223/240 moving frames (92.9%) and zero of 62 hidden frames. The virtual Uno accepted 185 replayed commands. Physical servo movement and moving-link alignment remain unverified.

[Software](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/05_Simulations/INDRA_D07_Software.zip) · [Test log](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D07_Test_Log.csv) · [Report](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_D07_Verification_Report_2027-01-01.pdf) · [Team update](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/D07_Updates_and_Files.md)

## Day 6 • Marker tracking and Uno simulation

The final moving test detected 211 of 239 frames. The other 28 positions were estimates. Wokwi acknowledged three commands. The AVR emulator accepted 118 recorded commands while the LED stream continued. Physical movement remains unverified.

[Software backup](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/05_Simulations/INDRA_D06_Software.zip) · [Test log](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D06_Test_Log.csv) · [Report](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_Verification_Report_2027-01-01.pdf) · [Team update](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/D06_Updates_and_Files.md)

## Day 5 · Battery checks and temporary PAN mount

The AP850 readings were 3.11 V per holder and 6.24 V combined without load. The PAN servo fits the temporary base. Both servos stayed unpowered. The stationary LED and LDR link remains the baseline demonstration.

[Day 5 report](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_Verification_Report_2026-12-30.pdf) · [Test log](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D05_Test_Log.csv) · [Bench photos](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/08_Photos_and_Videos/2026-12-29_D05_Evidence) · [Verification plan](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/01_Project_Overview/D05_Verification_Plan.md) · [Teardown and reassembly](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/09_Final_Assembly/D05_Teardown_and_Reassembly.md)

## Day 4 · Two-board optical test

Two independent Unos exchanged 18 frames in order. All passed CRC checks while the tracker ran with servo output disabled. The camera still identified a chair as a person at 0.60 confidence.

[Report](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_Verification_Report_2026-12-29.pdf) · [Team update](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/D04_Updates_and_Files.md) · [Test summary](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D04_Test_Log.csv) · [18-frame retest](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D04_Concurrent_Frames.csv)

[Transmitter](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/D04_Circuit_Diagrams/D04_01_Transmitter.pdf) · [Receiver](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/D04_Circuit_Diagrams/D04_02_Receiver.md) · [Eight sketches](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/INDRA_D04_Arduino) · [Optical Receiver](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/dashboard/pages/01_Optical_Receiver.py)

[Optical recovery](https://www.youtube.com/watch?v=17WiAS-QTxw) · [Camera dry run](https://www.youtube.com/watch?v=daj5HGH1M9w)

Open **Optical Receiver** for live COM8 messages. The main page uses simulated data.

## Day 2 sensor test

[Watch on YouTube](https://www.youtube.com/watch?v=avT_se_TzIg) · [Download the 1080p MP4](08_Photos_and_Videos/INDRA_Day2_Final.mp4)

See how the receiver responds to room light, a phone flashlight and a covered sensor. The video pairs the original footage with an LCD close-up. The readings panel summarizes the test separately from the footage.

## Day 3 · Single-board baseline

The Arduino Uno switched a red LED on and off to send each bit. A light-dependent resistor (LDR) converted the light into an analog reading. The Uno averaged 20 samples per bit, compared the result with a threshold and displayed the reconstructed byte on a 16×2 I²C LCD.

| Test | Observation |
| --- | --- |
| Clear light path | Sent 170 and received 170 |
| Blocked light path | Sent 170 and received 0 |
| Earlier repeats at threshold 230 | Some HIGH bits were missed |
| Final five runs at threshold 223 | **30/30 bytes and 240/240 bits matched** |

![Serial monitor showing the final five-run totals](08_Photos_and_Videos/2026-12-26_D03_Evidence/D03_HW_07_Optimized_Optical_Test.png)

One Uno timed both transmission and sampling. The final result covers six byte patterns repeated five times under those conditions. Day 4 tested two independent clocks.

## Software and simulation

- [Vision and tracking](04_Software_Development/INDRA-AI-v1.0) contains Python experiments with OpenCV, YOLO and Kalman filtering. Use config.example.json for the Day 4 dry run.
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
| [08 Photos and Videos](08_Photos_and_Videos) | Videos and reviewed screenshots |
| [09 Final Assembly](09_Final_Assembly) | Assembly planning |

## Next experiments

Verify receiver startup, then repeat the live message with tracking active. [Next tests](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/01_Project_Overview/D05_Verification_Plan.md)
