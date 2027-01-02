# Testing and Verification

## Day 8 • Optical text and offline replay

[Check the seven archived CSVs offline](D08_Offline_Verification.md) with Node.js 18+. The checker preserves expected failures and checks the recorded byte and frame counts.

The LED link delivered INDRA, HELLO and SRM in three successful runs. A blocked transmission retained only S. The combined camera and text test stopped at receiver startup before transmission.

[Run register](D08_Test_Log.csv) · [Two CLI tests](D08_Optical_Text_Log.csv) · [SRM](D08_SRM_Live.csv) · [HELLO replay](D08_HELLO_Replay.csv) · [Camera frames](D08_Tracking.csv) · [Tracking summary](D08_Tracking_Summary.csv) · [Replay checks](D08_Dashboard_Checks.csv)

## Day 7 • Optical link and receiver tracking

The stationary receiver logged 18/18 clean frames. The camera matched 223/240 moving frames (92.9%) and zero of 62 hidden frames. The virtual Uno accepted 185 replayed commands. Physical servo movement and moving-link alignment remain unverified.

[Software](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/05_Simulations/INDRA_D07_Software.zip) · [Test log](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D07_Test_Log.csv) · [Report](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_D07_Verification_Report_2027-01-01.pdf) · [Team update](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/D07_Updates_and_Files.md)

## Day 5 • 29–30 December 2026 IST

Both AA holders read 3.11 V. The combined pack read 6.24 V without load. Servo supply behavior under load, movement and marker tracking remain untested.

[Test log](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D05_Test_Log.csv) · [Day 5 report](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_Verification_Report_2026-12-30.pdf) · [Verification plan](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/01_Project_Overview/D05_Verification_Plan.md)

## Day 4 • 28–29 December 2026 IST

The first combined screenshot showed an unexplained 34 s gap. The repeat recorded 18 valid frames at 11–12 s intervals. The intentional CRC rejection was a separate test.

[Test summary](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D04_Test_Log.csv) · [18-frame retest](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D04_Concurrent_Frames.csv) · [Report](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_Verification_Report_2026-12-29.pdf)

Keep test conditions, expected and observed results, failures, fixes and repeat tests together.

## 25 December 2026 — Physical light response passed

Arduino B started on COM8 at 115200 baud. The initial room-light sample ranged from 933 to 945. The startup screenshot shows 928 to 944. A phone flashlight about 5 cm away lowered the reading to roughly 410. Covering the sensor raised it to 1023.

This confirms brightness response. Optical message decoding and the two-laptop demonstration remain untested. The receiver was dismantled and packed after testing. Repeat the baseline check after reassembly.

- INDRA_Day2_Final.mp4 (omitted)
- 2026-12-25_RX_Serial_Monitor.png (omitted)
- [INDRA_Verification_Report_2026-12-25.md](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_Verification_Report_2026-12-25.md)

## Day 3 • 26–27 December 2026 IST

[Optical test CSV](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D03_Optical_Test_Log.csv) • [Report](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_Verification_Report_2026-12-26.md) • [Evidence](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/08_Photos_and_Videos/2026-12-26_D03_Evidence)

- Manual reset during upload cleared the sync error. Restoring the missing 5 V jumper restored LCD power.
- Five initial pairs averaged 198 off and 262 on. Clear path 170 → 170. Blocked path 170 → 0. The operator confirmed three matches after clearing.
- At 230, separate logs show 85 → 5 and a 43/48 summary. The original sequence is incomplete. Three full debug sweeps then passed at 230.
- Final threshold 223 came from (202 + 244) / 2. Six patterns × five sweeps gave 30/30 bytes and 240/240 bits. Both ends used one clock.
- Next test independent timing, missing frames and rejection of damaged bytes.
