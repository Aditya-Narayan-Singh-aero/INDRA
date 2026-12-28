# Receiver B • 25 December 2026 • Revision 02
Stage 4.100 documents the intended layout after adding the potentiometer and sensor ground. Keep power disconnected pending manual verification of the breadboard connections. USB is visible at the board in the photograph. Its supply state is unknown.

Original bench photo (omitted)

- LCD GND to Uno GND (black), SDA to A4 (green), SCL to A5 (yellow).
- LCD VCC to E24 and Uno 5V to D24 (red).
- Potentiometer A20, A22, A24. White jumper C22 to C24.
- 1 kΩ resistor D20 to D15. LDR E15 to E10.
- Orange from C15 to Uno A0. Black from D10 to Uno GND.

Check row 15 alignment before proceeding. The LCD passed separately. The subsequent physical sensor test passed. See [TEST_RECORD.md](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/indra_rx_ldr_test/TEST_RECORD.md).
