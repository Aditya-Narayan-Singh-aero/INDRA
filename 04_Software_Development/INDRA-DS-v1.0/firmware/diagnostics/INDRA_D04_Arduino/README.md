# INDRA • Day 4 optical bench

Extract the archive and open the .ino file inside the folder of the same name. Each sketch is separate. Use Arduino Uno and 115200 baud. Receiver sketches require Wire and the LiquidCrystal_I2C library with lcd.init() support.

## Final dashboard pair

| Board | Sketch | Connections |
|---|---|---|
| A • transmitter • large breadboard | indra_tx_crc8 | D7 through 220 Ω to red LED anode, cathode to GND |
| B • receiver • small breadboard | indra_rx_crc8 | LDR from 5V to A0, 10 kΩ potentiometer outer terminals from A0 to GND, wiper unused. LCD at 0x27, SDA A4, SCL A5, 5V and GND |

Check the board port before any upload. The bench used COM3 for A and COM8 for B. Close Serial Monitor before connecting the dashboard. The sketches do not require a serial connection between boards.

The transmitter repeats 0, 255, 170, 85, 204 and 165. Each 500 ms symbol carries one bit. Each frame has a high start, eight data bits and eight CRC bits (MSB first), a high end marker and a low stop followed by 2 s idle. Expect one message every 11.5 s. Allow about 25 s for initial synchronization. CRC-8 uses polynomial 0x07 and initial value zero. The receiver reports NO SIGNAL after 10 s without a transition. The threshold of 363 came from this setup. Check light levels again after rebuilding.

## Earlier diagnostics

- indra_tx_blink_test with indra_rx_calibration or indra_rx_binary_test checks LED response.
- indra_tx_byte_test with indra_rx_byte_test checks byte 170.
- indra_tx_multibyte uses the same byte receiver. Compare the numeric sequence manually because its MATCH label checks only 170.

## Provenance

The CRC receiver is the saved original. Seven other sketches were reconstructed from the code supplied in the session. No firmware was read back from the boards. No dashboard, servo firmware or private logs are included.
