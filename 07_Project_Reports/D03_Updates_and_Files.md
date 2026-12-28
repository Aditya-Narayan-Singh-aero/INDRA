# INDRA • Day 3 update
26–27 December 2026 IST

- The red LED sent six different byte patterns to a light sensor. One Arduino timed both ends.
- Cardboard interrupted the pattern. Three matches followed removal without a reset.
- Earlier tests missed some HIGH bits. We set the detection threshold to 223 using the measured light levels.
- All 30 bytes and 240 bits matched in the final five runs.
- Next, test separate clocks, message checks and signal loss with two boards.

## Report and results

- [INDRA_Verification_Report_2026-12-26.pdf](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_Verification_Report_2026-12-26.pdf)
- [D03_Optical_Test_Log.csv](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D03_Optical_Test_Log.csv)
- D03_Updates_and_Files.md (this file)

## [Four wiring diagrams](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/03_Hardware_Development/D03_Circuit_Diagrams)

- [D03_01_LED_Blink.pdf](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/D03_Circuit_Diagrams/D03_01_LED_Blink.pdf)
- [D03_02_LCD_I2C.pdf](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/D03_Circuit_Diagrams/D03_02_LCD_I2C.pdf)
- [D03_03_LDR_Divider.pdf](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/D03_Circuit_Diagrams/D03_03_LDR_Divider.pdf)
- [D03_04_Optical_Loop.pdf](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/D03_Circuit_Diagrams/D03_04_Optical_Loop.pdf)

## [Arduino bench code](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench)

Open the ZIP for the Arduino IDE folder structure. The eight source files are also available individually.

- [indra_led_blink.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_led_blink.ino)
- [indra_lcd_display.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_lcd_display.ino)
- [indra_rx_ldr_test.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_rx_ldr_test.ino)
- [indra_optical_response_test.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_optical_response_test.ino)
- [indra_optical_binary_test.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_optical_binary_test.ino)
- [indra_optical_multibyte_test.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_optical_multibyte_test.ino)
- [indra_optical_multibyte_debug.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_optical_multibyte_debug.ino)
- [indra_optical_five_runs.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_optical_five_runs.ino)
- INDRA_D03_Arduino.zip (omitted)
- [README.md](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/README.md)

## [Evidence](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/08_Photos_and_Videos/2026-12-26_D03_Evidence)

D01 and D02 labels identify the original checks. The team recreated those captures during the Day 3 session. D03 covers physical bench tests.

- [D01_SIM_01_Dual_Servo_Verification.webp](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/08_Photos_and_Videos/2026-12-26_D03_Evidence/D01_SIM_01_Dual_Servo_Verification.webp) — Ready marker and three acknowledgements in the virtual Uno test.
- [D02_SIM_01_LCD_LDR_Verification.webp](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/08_Photos_and_Videos/2026-12-26_D03_Evidence/D02_SIM_01_LCD_LDR_Verification.webp) — LCD and serial readings reach 1015 with the virtual module.
- Camera dry-run • restricted original in My Drive — Person detection with 0.90 confidence. Original restricted to owner. Dry-run mode reported by operator.
- D01_SIM_03_Dashboard_Verification.webp (omitted) — Digital twin and signal plots at 95 degrees on both axes.
- D01_SIM_04_RF_Failure.webp (omitted) — RF jammed and optical link broken. Failover remains open.
- D01_SIM_05_Hamming_Noise_Verification.webp (omitted) — Dashboard displays single-bit recovery under injected noise.
- D01_SIM_06_LOS_Blockage.webp (omitted) — SNR fell to 2.1 dB. Optical status already showed broken.
- [D01_SIM_07_Kalman_Verification.webp](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/08_Photos_and_Videos/2026-12-26_D03_Evidence/D01_SIM_07_Kalman_Verification.webp) — Initialization, prediction and clamps at (639,479) and (0,0).
- D03_HW_01_LED_Blink_Test.webp (omitted) — LED on with series resistor. Operator confirmed the blink cycle.
- D03_HW_02_LCD_Display_Test.webp (omitted) — 16x2 display shows I.N.D.R.A. and RECEIVER READY.
- [D03_HW_03_Optical_Response.png](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/08_Photos_and_Videos/2026-12-26_D03_Evidence/D03_HW_03_Optical_Response.png) — First five pairs averaged 198 off and 262 on.
- [D03_HW_04_Binary_Transmission.png](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/08_Photos_and_Videos/2026-12-26_D03_Evidence/D03_HW_04_Binary_Transmission.png) — Clear path matched byte 170.
- [D03_HW_05_Optical_Blockage.png](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/08_Photos_and_Videos/2026-12-26_D03_Evidence/D03_HW_05_Optical_Blockage.png) — Expected 170 and received 0 for a blocked frame.
- [D03_HW_06_Multibyte_Verification.png](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/08_Photos_and_Videos/2026-12-26_D03_Evidence/D03_HW_06_Multibyte_Verification.png) — One complete sweep matched 6 bytes and 48 bits.
- [D03_HW_07_Optimized_Optical_Test.png](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/08_Photos_and_Videos/2026-12-26_D03_Evidence/D03_HW_07_Optimized_Optical_Test.png) — Final totals show 30/30 bytes and 240/240 bits. Operator reported threshold 223.

## Updated in place

- [Drive map](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/00_START_HERE_Drive_Architecture.md) and portfolio guide (omitted)
- Overview, hardware, diagnostics, simulations, test, report and media READMEs
- [Media log](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/08_Photos_and_Videos/Media_Log.csv)
