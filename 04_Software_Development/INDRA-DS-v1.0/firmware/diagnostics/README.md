# I.N.D.R.A. | Receiver diagnostics

## Day 4 • 28–29 December 2026 IST

Use indra_tx_crc8 on Uno A and indra_rx_crc8 on Uno B. The CRC receiver is the saved file. Seven earlier listings were recovered from the session.

[Eight sketches](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/INDRA_D04_Arduino) · [Transmitter](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/D04_Circuit_Diagrams/D04_01_Transmitter.pdf) · [Receiver](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/D04_Circuit_Diagrams/D04_02_Receiver.md)

These are independent test sketches for Arduino B. Uploading a sketch replaces the one currently on that board. Keep the servo controller and laser disconnected during receiver checks.

- [I2C scanner](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/indra_i2c_scanner) identifies the display address. Use 115200 baud.
- [LCD test](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/indra_rx_lcd_test) verifies visible text on both lines. The scanner and display tests passed on 25 December 2026.
- [LDR test](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/indra_rx_ldr_test) verified brightness response on 25 December 2026.

Each folder includes its own sketch, README and requirements. The original LCD test record is a pre-test checklist. See [Testing and verification](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/06_Testing_and_Verification) for the completed session record.

Development used one Windows laptop. Identify the receiver port again on the dedicated demonstration laptop. The scanner, LCD and LDR diagnostics test individual components.

## Day 3 • 26–27 December 2026 IST

[Optical bench](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench) contains eight session sketches and an Arduino IDE archive (omitted). The final sketch drives D7 and samples A0 with one shared clock, then stops after five runs. Threshold 223 gave 30/30 bytes and 240/240 bits on this layout. [Wiring](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/03_Hardware_Development/D03_Circuit_Diagrams) • [Test log](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/D03_Optical_Test_Log.csv)
