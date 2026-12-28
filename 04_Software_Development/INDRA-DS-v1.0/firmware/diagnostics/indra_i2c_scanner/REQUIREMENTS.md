# Requirements

| Component | Requirement |
| --- | --- |
| Board | Arduino Uno R3, receiver B |
| Display | JHD 162A 16×2 LCD with HW-61 I2C backpack |
| Interface | USB data cable and four existing LCD jumper connections |
| IDE | Arduino IDE 2.3.11 in the project environment |
| Board package | Arduino AVR Boards with Arduino Uno selected |
| Library | Wire, included with the Arduino AVR core |
| Serial monitor | 115200 baud |
| Scan range | 0x08 through 0x77 inclusive |

No Python environment, pip packages or additional Arduino libraries are required for this scanner. LiquidCrystal I2C is used by the separate display sketch. Leave the project requirements.txt unchanged.
