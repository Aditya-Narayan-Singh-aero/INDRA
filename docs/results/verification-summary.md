# Verification summary — Days 1–3

Compiled on 28 December 2026 (IST) from the existing project records. This is a public-facing technical summary, not a replacement for the original team reports.

## Day 1 — software and simulation

- [Dual-servo simulation](../evidence/D01_SIM_01_Dual_Servo_Verification.webp), software dry-run, [Kalman verification](../evidence/D01_SIM_07_Kalman_Verification.webp), and dashboard loopback checks were recorded. Powered physical servo operation was not verified.
- Mathematical Hamming checks: 128/128 clean and single-bit cases; digital frame checks: 16,384 cases in the reported test.
- Synthetic channel: 767/768 clear-path frames correct; with partial blockage, 96/768 correct and 672/768 incorrect. These are simulation results, not a physical optical-link performance estimate.

## Day 2 — receiver diagnostics

- [LCD/LDR simulation](../evidence/D02_SIM_01_LCD_LDR_Verification.webp); the physical I²C LCD was identified at address 0x27.
- With the Day 2 divider, the recorded dark reading was 1023, ambient readings 933–945, and a bright reading approximately 410. The divider was later changed; these readings are not directly interchangeable with Day 3.

## Day 3 — physical optical bench

- Red LED blink, LCD status display and light-sensitive divider were tested. With the Day 3 divider, dark was 0, ambient approximately 200 and bright approximately 870.
- [LED response](../evidence/D03_HW_03_Optical_Response.png): first five pairs averaged 198 OFF and 262 ON (difference 64 ADC counts).
- [Clear path](../evidence/D03_HW_04_Binary_Transmission.png): byte 170 received correctly. [Obstructed path](../evidence/D03_HW_05_Optical_Blockage.png): byte 170 received as 0. Three subsequent matches were reported after restoring the path.
- [Six-pattern test](../evidence/D03_HW_06_Multibyte_Verification.png): one recorded run passed 6/6 bytes and 48/48 bits. Earlier repeatability excerpts include failures (5/6 and 4/6 byte results); the earlier aggregate is unresolved.
- Detailed debug: three complete cycles passed 144/144 bits, with OFF readings 198–202 and ON readings 244–248.
- [Final five-run test](../evidence/D03_HW_07_Optimized_Optical_Test.png): threshold 223, 30/30 bytes and 240/240 bits correct across six patterns in each of five runs. The final result is a limited observed sample, not a reliability guarantee.

All Day 3 optical results used one Arduino timing both LED and LDR. Independent clocks, varied ambient conditions, longer ranges and detection/rejection of corrupted frames have not been established.

## Repository migration checks (28 December 2026)

The copied Python sources passed syntax parsing (13/13). Three historical geometry unit tests passed. Hamming clean/single-error nibble checks passed 128/128 and one synthetic DSP run recovered byte 170. These are software checks only. No new physical hardware test, full camera test, or full dashboard launch was performed.

See the [original Day 3 test table](D03_Optical_Test_Log.csv) for evidence identifiers and limitations.
