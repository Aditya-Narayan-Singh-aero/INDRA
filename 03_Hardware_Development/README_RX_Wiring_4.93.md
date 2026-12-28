# Receiver B | Stage 4.93 wiring record
25 December 2026 • Partial circuit • USB disconnected

[Open the wiring diagram](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/03_Hardware_Development/INDRA_RX_Wiring_4.93.pdf)

The builder confirmed the following connections. The LCD passed its standalone test before the sensor assembly began.

| Colour or component | End one | End two |
| --- | --- | --- |
| Black | LCD GND | Uno B GND |
| Red | LCD VCC | Uno B 5V |
| Green | LCD SDA | Uno B A4 |
| Yellow | LCD SCL | Uno B A5 |
| Orange | Small breadboard C15 | Uno B A0 |
| Bare LDR | E10 | E15 |
| 1 kΩ resistor | D15 | D20 |

C15, D15 and E15 share one junction. E10 and D20 are open at this checkpoint. The potentiometer and sensor ground are pending. This snapshot is incomplete and should stay unpowered. A later revision will record the confirmed changes.
