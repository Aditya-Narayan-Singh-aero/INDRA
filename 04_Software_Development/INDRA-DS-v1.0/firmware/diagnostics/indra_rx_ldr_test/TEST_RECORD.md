# Receiver test record | 25 December 2026

- Wokwi diagnostic readings at 0.1, 500 and 100000 lux were 1015, 250 and 8.
- Builder confirmed rows 15 and 24.
- Stage 4.103 passed. Both lines of the original LCD test remained visible after the sensor was connected.

## 25 December 2026 — Physical light response passed

Arduino B started on COM8 at 115200 baud. The initial room-light sample ranged from 933 to 945. The startup screenshot shows 928 to 944. A phone flashlight about 5 cm away lowered the reading to roughly 410. Covering the sensor raised it to 1023.

This confirms brightness response. Optical message decoding and the two-laptop demonstration remain untested. The receiver was dismantled and packed after testing. Repeat the baseline check after reassembly.

- 2026-12-25_RX_LDR_Response_Test.mp4 (omitted)
- 2026-12-25_RX_Serial_Monitor.png (omitted)
- [INDRA_Verification_Report_2026-12-25.pdf](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_Verification_Report_2026-12-25.pdf)
