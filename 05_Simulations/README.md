# Simulations

## Day 4 • 28–29 December 2026 IST

The main page plots simulated signals. For live received bytes open the separate Optical Receiver page.

[Optical Receiver](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/dashboard/pages/01_Optical_Receiver.py) · [Test summary](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D04_Test_Log.csv)

Wokwi project exports, settings and screenshots. Label simulated outputs clearly.

## Day 3 • 26–27 December 2026 IST

The team recreated earlier checks. Evidence filenames retain their D01 and D02 test labels. The tracker camera capture is owner-restricted.

- [D01_SIM_01_Dual_Servo_Verification.webp](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/08_Photos_and_Videos/2026-12-26_D03_Evidence/D01_SIM_01_Dual_Servo_Verification.webp) — Ready marker and three acknowledgements in the virtual Uno test.
- [D02_SIM_01_LCD_LDR_Verification.webp](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/08_Photos_and_Videos/2026-12-26_D03_Evidence/D02_SIM_01_LCD_LDR_Verification.webp) — LCD and serial readings reach 1015 with the virtual module.
- D01_SIM_03_Dashboard_Verification.webp (omitted) — Digital twin and signal plots at 95 degrees on both axes.
- D01_SIM_04_RF_Failure.webp (omitted) — RF jammed and optical link broken. Failover remains open.
- D01_SIM_05_Hamming_Noise_Verification.webp (omitted) — Dashboard displays single-bit recovery under injected noise.
- D01_SIM_06_LOS_Blockage.webp (omitted) — SNR fell to 2.1 dB. Optical status already showed broken.
- [D01_SIM_07_Kalman_Verification.webp](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/08_Photos_and_Videos/2026-12-26_D03_Evidence/D01_SIM_07_Kalman_Verification.webp) — Initialization, prediction and clamps at (639,479) and (0,0).

The physical optical tests used shared timing on Uno B. [Results](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D03_Optical_Test_Log.csv)
