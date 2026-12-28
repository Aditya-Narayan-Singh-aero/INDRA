# Day 4 • Uno B and the small breadboard

Disconnect power before changing wiring. Use one continuous segment of each supply rail.

| Component | Connection | Colour |
| --- | --- | --- |
| Supply | 5V to + rail and + rail to E15 | Red |
| Ground | GND to − rail and − rail to E24 | Black |
| LDR | C15 to C20 | Component leads |
| 10 kΩ potentiometer | Outer pins A20 and A24, center A22 open | Component leads |
| Sensor | D20 to A0 | Orange |
| LCD | VCC to + rail and GND to Uno B GND | Red and black |
| LCD data | SDA to A4 and SCL to A5 | Green and yellow |

The signal increased from 175 to 550 when the LED lit. Recheck the 363 threshold after alignment. LCD address 0x27. Receiver baud rate 115200.
