# Hardware Development

## Day 5 • 29–30 December 2026 IST

The PAN servo fits the 15 × 15 cm base. Screws did not grip the cardboard, so the tabs are taped and the underside is braced. Check clearance and stability before any powered trial. TILT remains loose.

[Bench photos](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/08_Photos_and_Videos/2026-12-29_D05_Evidence) · [Day 5 report](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_Verification_Report_2026-12-30.pdf) · [Teardown and reassembly](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/09_Final_Assembly/D05_Teardown_and_Reassembly.md)

## Day 4 • 28–29 December 2026 IST

Uno A on the large board drives the LED on D7. Uno B on the small board reads A0 and sends CRC events. Recheck threshold 363 after alignment.

[Transmitter](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/D04_Circuit_Diagrams/D04_01_Transmitter.pdf) · [Receiver](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/D04_Circuit_Diagrams/D04_02_Receiver.md) · [Eight sketches](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/INDRA_D04_Arduino)

Board assignments, labelled wiring diagrams, parts inventory and assembly notes.

## Receiver B

For the 25 December setup, use [INDRA_RX_Wiring_4.100.pdf](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/INDRA_RX_Wiring_4.100.pdf) and [README_RX_Wiring_4.100.md](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/README_RX_Wiring_4.100.md) for reassembly. Stage 4.93 is an earlier partial layout. The receiver was packed after testing.

## Day 3 • 26–27 December 2026 IST

[Four bench drawings](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/03_Hardware_Development/D03_Circuit_Diagrams) record the D7 blink circuit, direct LCD check, adjustable A0 divider and combined optical setup. For this run the LDR sat on the 5 V side and the 10 kΩ potentiometer returned to ground. More light raised A0. Stage 4.100 covers the earlier circuit with a 1 kΩ resistor and opposite response.

The temporary test used one Uno B. The planned separate boards use the large breadboard for TX and the small one for RX. Disconnect USB before moving leads.

[Combined layout](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/D03_Circuit_Diagrams/D03_04_Optical_Loop.pdf) • [Test log](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D03_Optical_Test_Log.csv)
